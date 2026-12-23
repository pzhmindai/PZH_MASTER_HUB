#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PZH Bridge: Telegram-controlled GPT/Claude supervisor-builder loop via Zharf.
This is an independent API client, NOT a connection to a live ChatGPT conversation.
No shell commands, deployments, publishing, purchases, or destructive actions run.
"""
from __future__ import annotations
import json, os, re, time, urllib.request, urllib.error
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
def load_dotenv() -> None:
    path = ROOT / ".env"
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))

load_dotenv()
WORKSPACE = (ROOT / os.getenv("PZH_WORKSPACE", "workspace")).resolve()
STATE = ROOT / "state"
PENDING = STATE / "pending.json"
WRITE_BLOCK = re.compile(r"\x60\x60\x60write:([^\n]+)\n(.*?)\x60\x60\x60", re.S)


def env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        raise RuntimeError(f"تنظیم {name} انجام نشده است؛ کلید را فقط در محیط امن لپ‌تاپ وارد کنید.")
    return value


def http_json(url: str, headers: dict[str, str], payload: dict[str, Any] | None = None, timeout: int = 120) -> dict[str, Any]:
    data = None if payload is None else json.dumps(payload, ensure_ascii=False).encode()
    req = urllib.request.Request(url, data=data, headers=headers, method="GET" if payload is None else "POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:1200]
        raise RuntimeError(f"پاسخ سرویس {e.code}: {detail}") from e


class Zharf:
    def __init__(self) -> None:
        self.key = env("ZHARF_API_KEY")
        self.openai_base = os.getenv("ZHARF_OPENAI_BASE", "https://platform.zharf.ai/v1").rstrip("/")
        self.anthropic_base = os.getenv("ZHARF_ANTHROPIC_BASE", "https://platform.zharf.ai/anthropic").rstrip("/")
        self.gpt_model = env("PZH_GPT_MODEL")
        self.claude_model = env("PZH_CLAUDE_MODEL")
        self.headers = {"Authorization": f"Bearer {self.key}", "Content-Type": "application/json"}

    def gpt(self, system: str, messages: list[dict[str, str]]) -> str:
        data = http_json(self.openai_base + "/chat/completions", self.headers,
                         {"model": self.gpt_model, "messages": [{"role": "system", "content": system}, *messages], "temperature": 0.2})
        return data["choices"][0]["message"]["content"].strip()

    def claude(self, system: str, messages: list[dict[str, str]]) -> str:
        headers = {"x-api-key": self.key, "anthropic-version": "2023-06-01", "content-type": "application/json"}
        data = http_json(self.anthropic_base + "/v1/messages", headers,
                         {"model": self.claude_model, "max_tokens": 4096, "system": system,
                          "messages": [{"role": m["role"], "content": m["content"]} for m in messages]})
        return "".join(x.get("text", "") for x in data.get("content", []) if x.get("type") == "text").strip()


SUPERVISOR = """You are PZH's independent planning and quality-review agent. Give concrete, small directives to the builder. After receiving its output and actual file-application results, review them. Reply with exactly one of: DIRECTIVES: ... / APPROVE: ... / REJECT: ... . Do not claim external actions occurred. Persian preferred."""
BUILDER = """You are PZH's implementation agent. Follow the supervisor's directives. For file changes, emit complete files only in blocks formatted exactly as ```write:relative/path.ext followed by content and closing fence. Never emit shell commands as executable instructions. Never request or write secrets. Do not perform deployments, publishing, purchases, deletion, account changes or other external actions; report those as requiring owner approval. Persian preferred."""


def safe_path(relative: str) -> Path:
    p = Path(relative)
    if p.is_absolute() or ".." in p.parts or not p.parts:
        raise ValueError("مسیر فایل مجاز نیست")
    target = (WORKSPACE / p).resolve()
    if WORKSPACE not in target.parents:
        raise ValueError("مسیر خارج از workspace است")
    if p.name == ".env" or p.suffix.lower() in {".pem", ".key", ".p12"}:
        raise ValueError("نوشتن فایل حساس مسدود است")
    return target


def extract_files(text: str) -> list[dict[str, str]]:
    items = []
    for name, body in WRITE_BLOCK.findall(text):
        safe_path(name.strip())
        items.append({"path": name.strip(), "content": body.rstrip() + "\n"})
    return items


def telegram(method: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    token = env("TELEGRAM_BOT_TOKEN")
    return http_json(f"https://api.telegram.org/bot{token}/{method}", {"Content-Type": "application/json"}, payload, timeout=40)


def send(chat_id: int, text: str) -> None:
    telegram("sendMessage", {"chat_id": chat_id, "text": text[:3900], "disable_web_page_preview": True})


def run_task(client: Zharf, chat_id: int, objective: str) -> None:
    WORKSPACE.mkdir(parents=True, exist_ok=True)
    STATE.mkdir(parents=True, exist_ok=True)
    listing = [str(p.relative_to(WORKSPACE)) for p in WORKSPACE.rglob("*") if p.is_file()][:150]
    ctx = f"OBJECTIVE:\n{objective}\n\nWORKSPACE FILES:\n{listing or '(empty)'}"
    supervisor_messages = [{"role": "user", "content": ctx}]
    for round_no in range(1, 4):
        directive = client.gpt(SUPERVISOR, supervisor_messages)
        supervisor_messages.append({"role": "assistant", "content": directive})
        if directive.strip().upper().startswith("APPROVE"):
            send(chat_id, "بازبینی ناظر: تأیید شد.\n" + directive[:2500])
            return
        build = client.claude(BUILDER, [{"role": "user", "content": ctx + "\n\nDIRECTIVES:\n" + directive}])
        try:
            files = extract_files(build)
        except Exception as e:
            send(chat_id, f"فایل‌سازی متوقف شد: {e}")
            return
        if files:
            if PENDING.exists():
                send(chat_id, "یک پیشنهاد فایل دیگر در انتظار تصمیم است؛ ابتدا /approve یا /reject را بزن.")
                return
            PENDING.write_text(json.dumps({"chat_id": chat_id, "objective": objective, "round": round_no, "files": files}, ensure_ascii=False, indent=2), encoding="utf-8")
            names = "\n".join(f"• {x['path']}" for x in files)
            send(chat_id, f"فایل‌های پیشنهادی آماده‌اند؛ هنوز چیزی ذخیره نشده است.\n{names}\n\nبرای ذخیره /approve و برای رد /reject را بزن.")
            return
        supervisor_messages.append({"role": "user", "content": "BUILDER OUTPUT:\n" + build + "\n\nNo files were emitted. Review and respond APPROVE / REJECT / DIRECTIVES."})
    send(chat_id, "سه دور بررسی انجام شد؛ تأیید نهایی حاصل نشد.\n" + build[:2500])


def reject(chat_id: int) -> None:
    if not PENDING.exists():
        send(chat_id, "درخواست معلقی برای رد کردن وجود ندارد.")
        return
    item = json.loads(PENDING.read_text(encoding="utf-8"))
    if item.get("chat_id") != chat_id:
        send(chat_id, "این درخواست متعلق به این گفتگو نیست.")
        return
    PENDING.unlink(missing_ok=True)
    send(chat_id, "درخواست فایل رد شد.")


def approve(chat_id: int, client: Zharf) -> None:
    if not PENDING.exists():
        send(chat_id, "فایل در انتظار تأیید وجود ندارد.")
        return
    item = json.loads(PENDING.read_text(encoding="utf-8"))
    if item.get("chat_id") != chat_id:
        send(chat_id, "این درخواست متعلق به این گفتگو نیست.")
        return
    # Preflight every destination before writing anything; never overwrite existing files.
    destinations = []
    seen = set()
    for f in item["files"]:
        target = safe_path(f["path"])
        normalized = str(target).casefold()
        if normalized in seen:
            send(chat_id, f"ذخیره متوقف شد؛ مسیر تکراری در پیشنهاد وجود دارد: {f['path']}")
            return
        seen.add(normalized)
        if target.exists():
            send(chat_id, f"ذخیره متوقف شد؛ فایل از قبل وجود دارد و بازنویسی نمی‌شود: {f['path']}")
            return
        destinations.append((f, target))
    written = []
    for f, target in destinations:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(f["content"], encoding="utf-8")
        written.append(f["path"])
    PENDING.unlink(missing_ok=True)
    review_context = "The owner approved writing these files. Review the actual saved contents and return APPROVE or REJECT with concise reasons. Do not claim tests or external actions.\n\n" + "\n\n".join(f"FILE: {name}\n" + (WORKSPACE / name).read_text(encoding="utf-8") for name in written)
    try:
        review = client.gpt(SUPERVISOR, [{"role": "user", "content": review_context}])
    except Exception as e:
        review = "بازبینی GPT انجام نشد: " + str(e)[:800]
    send(chat_id, "فایل‌ها در workspace محلی ذخیره شدند:\n" + "\n".join("• " + x for x in written) + "\n\nنتیجه بازبینی GPT:\n" + review[:2200] + "\n\nاین مرحله هنوز به معنی تست اجرایی، commit یا انتشار نیست.")


def main() -> None:
    allowed = {int(x.strip()) for x in env("TELEGRAM_ALLOWED_USER_IDS").split(",") if x.strip()}
    client = Zharf()
    offset = 0
    print("PZH Bridge started; Telegram polling active. No shell or deployment actions enabled.")
    while True:
        try:
            data = telegram(f"getUpdates?timeout=25&offset={offset}")
            for update in data.get("result", []):
                offset = update["update_id"] + 1
                msg = update.get("message") or {}
                chat = msg.get("chat") or {}
                chat_id = chat.get("id")
                user_id = (msg.get("from") or {}).get("id")
                body = (msg.get("text") or "").strip()
                # Restrict control to allowlisted users in private chats.
                if user_id not in allowed or not chat_id or chat.get("type") != "private" or chat_id != user_id:
                    continue
                if body == "/start":
                    send(chat_id, "PZH Bridge آماده است. هدف را به صورت پیام بفرست.\n/approve ذخیره فایل پیشنهادی\n/reject رد فایل پیشنهادی")
                elif body == "/approve":
                    approve(chat_id, client)
                elif body == "/reject":
                    reject(chat_id)
                elif body.startswith("/"):
                    send(chat_id, "فرمان شناخته نشد.")
                else:
                    send(chat_id, "درخواست دریافت شد؛ در حال برنامه‌ریزی و اجرا…")
                    try:
                        run_task(client, chat_id, body)
                    except Exception as e:
                        send(chat_id, "اجرای مأموریت متوقف شد: " + str(e)[:2500])
        except Exception as e:
            print("poll error:", str(e)[:500])
            time.sleep(5)


if __name__ == "__main__":
    main()
