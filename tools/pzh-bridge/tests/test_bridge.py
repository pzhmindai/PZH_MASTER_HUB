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
