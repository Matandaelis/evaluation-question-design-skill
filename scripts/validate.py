#!/usr/bin/env python3
"""Validate the skill, agents and plugin manifests. Standard library only.

Checks:
  - SKILL.md frontmatter (name format, matches folder, description length, no angle brackets)
  - SKILL.md length (< 500 lines, per skill authoring guidance)
  - agents/*.md frontmatter (name matches filename, description present)
  - plugin.json / marketplace.json parse, and versions agree with CITATION.cff
  - every relative Markdown link resolves to an existing file or folder

Run from the repository root:  python scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
AGENTS = ROOT / "agents"
errors = []


def err(msg):
    errors.append(msg)


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return {}, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields, text


def check_skills():
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    if not skill_files:
        err("no skills/*/SKILL.md found")
    for path in skill_files:
        rel = path.relative_to(ROOT)
        fm, text = frontmatter(path)
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
            err(f"{rel}: name '{name}' must be 1-64 chars of lowercase letters, digits, hyphens")
        if name != path.parent.name:
            err(f"{rel}: name '{name}' does not match folder '{path.parent.name}'")
        if not desc or len(desc) > 1024:
            err(f"{rel}: description must be 1-1024 chars (got {len(desc)})")
        if "<" in desc or ">" in desc:
            err(f"{rel}: description must not contain angle brackets")
        lines = len(text.splitlines())
        if lines >= 500:
            err(f"{rel}: {lines} lines; move detail into references/ (limit 500)")


def check_agents():
    for path in sorted(AGENTS.glob("*.md")):
        rel = path.relative_to(ROOT)
        fm, _ = frontmatter(path)
        if fm.get("name") != path.stem:
            err(f"{rel}: name '{fm.get('name')}' must match filename '{path.stem}'")
        if not fm.get("description"):
            err(f"{rel}: description is required")


def check_manifests():
    versions = {}
    for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        try:
            data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            err(f"{rel}: {e}")
            continue
        if rel.endswith("plugin.json"):
            versions[rel] = data.get("version")
        else:
            for plugin in data.get("plugins", []):
                versions[f"{rel} ({plugin.get('name')})"] = plugin.get("version")
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    m = re.search(r"^version:\s*(\S+)", cff, re.M)
    versions["CITATION.cff"] = m.group(1) if m else None
    if len(set(versions.values())) != 1:
        err(f"version mismatch: {versions}")


LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def check_links():
    for path in ROOT.rglob("*.md"):
        if any(part in {"node_modules", ".git", "dist"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in LINK.findall(text):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            target = target.split("#")[0]
            if target and not (path.parent / target).exists():
                err(f"{path.relative_to(ROOT)}: broken link -> {target}")


def main():
    check_skills()
    check_agents()
    check_manifests()
    check_links()
    if errors:
        print("Validation failed:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
