# PZH Bridge — Zharf-backed supervisor / builder

A small Windows-friendly local service controlled from a private Telegram bot. It calls both the configured GPT model and Claude model through Zharf, then returns results to Telegram. The GPT model here is an **independent API model**, not this live ChatGPT conversation.

## Current scope
- GPT supervisor + Claude builder, both routed through Zharf.
- Telegram polling with a numeric user allowlist.
- Claude can propose complete file contents; files are written only after /approve in Telegram.
- Workspace path validation; .env and key files are blocked.
- No shell execution, Git push, Cloudflare deployment, publishing, purchases, deletion, or account changes.

## Setup on Windows
1. Install Python 3.11+.
2. Copy .env.example to .env in this folder.
3. Fill ZHARF_API_KEY, PZH_GPT_MODEL, PZH_CLAUDE_MODEL, TELEGRAM_BOT_TOKEN, and TELEGRAM_ALLOWED_USER_IDS locally. Never put secrets in GitHub or ChatGPT.
4. Run python bridge.py.
5. Open the Telegram bot and send /start, then a small task.

## Important
- Use model identifiers actually available to the account; no model SKU is assumed.
- API subscription/credit coverage must be confirmed in the Zharf account. This program never tops up or purchases anything.
- The first live model request may consume Zharf quota. Do not run it until the owner intentionally configures credentials and starts the service.
- This is the first integration milestone, not the complete PZH command center. GitHub and Cloudflare actions are not enabled yet.
