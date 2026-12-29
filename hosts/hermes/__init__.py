"""Native Hermes plugin integration for the Obsidian Vault Assistant."""
from fnmatch import fnmatchcase
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def validate_rules(rules: dict) -> dict:
    if not isinstance(rules, dict) or any(not isinstance(patterns, list) or any(not isinstance(pattern, str) for pattern in patterns) for patterns in rules.values()):
        raise ValueError("Invalid documentation hook rules")
    return rules


def documentation_reminder(coding: bool, attempt: int, changed_paths: list, **kwargs):
    if not coding or attempt:
        return None
    first_absolute = next((Path(value) for value in changed_paths if Path(value).is_absolute()), None)
    location = Path(kwargs.get("cwd") or (first_absolute.parent if first_absolute else Path.cwd())).resolve()
    result = subprocess.run(["git", "-C", str(location), "rev-parse", "--show-toplevel"],
                            capture_output=True, text=True, check=False)
    cwd = Path(result.stdout.strip()) if result.returncode == 0 else location
    settings = cwd / ".obsidian-vault-assistant.json"
    config = json.loads(settings.read_text()) if settings.exists() else {}
    if config.get("documentationHook") is False:
        return None
    rules = validate_rules(config.get("rules") or json.loads((ROOT / "hooks/rules.json").read_text()))
    paths = []
    for value in changed_paths:
        path = Path(value)
        if path.is_absolute():
            try:
                path = path.relative_to(cwd)
            except ValueError:
                continue
        paths.append(path.as_posix())
    categories = sorted({label for label, patterns in rules.items()
                         if any(fnmatchcase(path, pattern) for path in paths for pattern in patterns)})
    if not categories:
        return None
    return {"action": "continue", "message": (
        "Wesentliche Projektänderungen wurden erkannt (" + ", ".join(categories) + "). "
        "Prüfe mit dem project-documentation-Skill die kanonischen Obsidian-Projektnotizen. "
        "Berücksichtige den Auftrag und die Vault-Berechtigungen. Melde offene Dokumentation "
        "bei fehlendem Zugriff oder unklarer Zuordnung."
    )}


def register(ctx):
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        ctx.register_skill(skill.parent.name, skill)
    ctx.register_hook("pre_verify", documentation_reminder)
