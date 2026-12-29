#!/usr/bin/env python3
"""Exercise native hook contracts using a disposable Git repository."""
from __future__ import annotations
import importlib.util
import json
import os
import shutil
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def hook(root: Path, host: str, phase: str, extra: dict) -> dict:
    payload = {"cwd": str(root), "session_id": "integration-test", **extra}
    result = subprocess.run(["/bin/sh", str(ROOT / "hooks/run.sh"), host, phase],
                            input=json.dumps(payload), text=True, capture_output=True, check=True)
    return json.loads(result.stdout)


def manifest_hook(root: Path, manifest: str, phase: str, payload: dict) -> dict:
    definition = json.loads((ROOT / "hooks" / (manifest + ".json")).read_text())["hooks"]
    event = ("beforeSubmitPrompt" if phase == "start" else "stop") if manifest in ("cursor", "grok") else (
        "UserPromptSubmit" if phase == "start" else "Stop")
    entry = definition[event][0]
    command = (entry["hooks"][0] if "hooks" in entry else entry)["command"]
    environment = {**os.environ, **{key: str(ROOT) for key in
                   ("PLUGIN_ROOT", "CLAUDE_PLUGIN_ROOT", "CURSOR_PLUGIN_ROOT", "GROK_PLUGIN_ROOT")}}
    result = subprocess.run(["/bin/sh", "-c", command], input=json.dumps(payload),
                            text=True, capture_output=True, check=True, env=environment)
    return json.loads(result.stdout)


def check_hermes(root: Path) -> None:
    package = root / "hermes-package"
    package.mkdir()
    shutil.copy(ROOT / "hosts/hermes/__init__.py", package / "__init__.py")
    shutil.copytree(ROOT / "skills", package / "skills")
    shutil.copytree(ROOT / "hooks", package / "hooks")
    spec = importlib.util.spec_from_file_location("obsidian_test_plugin", package / "__init__.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load Hermes plugin")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    class Registry:
        def __init__(self) -> None:
            self.skills: list[str] = []
            self.hooks: dict = {}
        def register_skill(self, name: str, file: Path) -> None:
            assert file.is_file()
            self.skills.append(name)
        def register_hook(self, name: str, callback) -> None:
            self.hooks[name] = callback
    registry = Registry()
    module.register(registry)
    assert "project-documentation" in registry.skills
    callback = registry.hooks["pre_verify"]
    assert callback(coding=True, attempt=0, changed_paths=["skills/example/SKILL.md"], cwd=str(root))["action"] == "continue"
    assert callback(coding=True, attempt=1, changed_paths=["skills/example/SKILL.md"], cwd=str(root)) is None
    assert callback(coding=False, attempt=0, changed_paths=["skills/example/SKILL.md"], cwd=str(root)) is None
    shutil.rmtree(package)


with tempfile.TemporaryDirectory(prefix="obsidian-doc-hook-test-") as directory:
    root = Path(directory)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    note = root / "skills/demo/SKILL.md"
    note.parent.mkdir(parents=True)
    note.write_text("existing change")
    check_hermes(root)
    for manifest in ("codex", "claude", "cursor", "grok", "grok-terminal"):
        payload = {"cwd": str(root), "session_id": "manifest-test", "conversation_id": "manifest-test"}
        assert manifest_hook(root, manifest, "start", payload) == {}
        note.write_text(note.read_text() + " manifest")
        result = manifest_hook(root, manifest, "stop", payload)
        assert ("followup_message" if manifest in ("cursor", "grok") else "reason") in result
    for host in ("codex", "claude", "cursor", "grok"):
        assert hook(root, host, "start", {}) == {}
        assert hook(root, host, "stop", {}) == {}, "old changes must not trigger"
        hook(root, host, "start", {})
        note.write_text(note.read_text() + " changed")
        result = hook(root, host, "stop", {"status": "completed"} if host in ("cursor", "grok") else {})
        assert ("followup_message" if host in ("cursor", "grok") else "reason") in result
        assert hook(root, host, "stop", {"stop_hook_active": True}) == {}
        hook(root, host, "start", {})
        (root / "style.css").write_text("body {}")
        assert hook(root, host, "stop", {}) == {}
    (root / ".obsidian-vault-assistant.json").write_text('{"documentationHook": false}')
    assert hook(root, "codex", "start", {}) == {}
    assert hook(root, "codex", "stop", {}) == {}
    (root / ".obsidian-vault-assistant.json").unlink()
    hook(root, "codex", "start", {})
    note.unlink()
    assert hook(root, "codex", "stop", {})["decision"] == "block"
print("Native documentation hook integration checks passed.")
