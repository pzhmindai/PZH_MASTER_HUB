import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("bridge", Path(__file__).parents[1] / "bridge.py")
bridge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bridge)


def test_extract_file_block(monkeypatch, tmp_path):
    monkeypatch.setattr(bridge, "WORKSPACE", tmp_path / "workspace")
    files = bridge.extract_files("```write:docs/hello.md\nhello\n```")
    assert files == [{"path": "docs/hello.md", "content": "hello\n"}]


def test_reject_path_escape(monkeypatch, tmp_path):
    monkeypatch.setattr(bridge, "WORKSPACE", tmp_path / "workspace")
    try:
        bridge.extract_files("```write:../outside.txt\nnope\n```")
    except ValueError:
        pass
    else:
        raise AssertionError("path traversal was not rejected")


def test_reject_env_file(monkeypatch, tmp_path):
    monkeypatch.setattr(bridge, "WORKSPACE", tmp_path / "workspace")
    try:
        bridge.extract_files("```write:.env\nSECRET=x\n```")
    except ValueError:
        pass
    else:
        raise AssertionError(".env write was not rejected")


def test_reject_cannot_remove_another_chat_request(monkeypatch, tmp_path):
    import json

    pending = tmp_path / "pending.json"
    pending.write_text(json.dumps({"chat_id": 111, "files": []}), encoding="utf-8")
    monkeypatch.setattr(bridge, "PENDING", pending)
    sent = []
    monkeypatch.setattr(bridge, "send", lambda chat_id, message: sent.append((chat_id, message)))

    bridge.reject(222)

    assert pending.exists()
    assert sent and "не принадлежит" in sent[0][1]


def test_approve_does_not_overwrite_existing_file(monkeypatch, tmp_path):
    import json

    workspace = tmp_path / "workspace"
    workspace.mkdir()
    existing = workspace / "keep.txt"
    existing.write_text("original", encoding="utf-8")
    pending = tmp_path / "pending.json"
    pending.write_text(json.dumps({
        "chat_id": 111,
        "files": [{"path": "keep.txt", "content": "replacement\n"}],
    }), encoding="utf-8")
    monkeypatch.setattr(bridge, "WORKSPACE", workspace)
    monkeypatch.setattr(bridge, "PENDING", pending)
    sent = []
    monkeypatch.setattr(bridge, "send", lambda chat_id, message: sent.append((chat_id, message)))

    bridge.approve(111, object())

    assert existing.read_text(encoding="utf-8") == "original"
    assert pending.exists()
    assert sent and "بازنویسی نمی‌شود" in sent[0][1]
