"""Validate repository assets that do not need a platform CLI to load."""
import json
import sys
from pathlib import Path

import tomllib
import yaml

REQUIRED_FILES = (
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    "gemini-extension.json",
    "AGENTS.md",
    "GEMINI.md",
    "README.md",
    "commands/build-deck.md",
    "commands/build-deck.toml",
    "scripts/pptx_helpers.py",
    "scripts/render_qa.sh",
    "scripts/sync_claude_agents.py",
    "skills/sales-deck-builder/SKILL.md",
    "skills/sales-deck-builder/references/layout-patterns.md",
    "skills/sales-deck-builder/references/design-tokens.md",
    "skills/sales-deck-builder/references/qa-checklist.md",
)
AGENT_FILES = (
    "orchestrator.md",
    "codebase-analyst.md",
    "web-researcher.md",
    "commercial-strategist.md",
    "story-architect.md",
    "slide-engineer.md",
    "visual-qa.md",
)
EXPECTED_REPOSITORY_NAME = "sales-deck-builder-skills"


def _load_json(path, errors):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"{path}: {error}")
        return None
    if not isinstance(data, dict):
        errors.append(f"{path}: top-level JSON value must be an object")
        return None
    return data


def _load_frontmatter(path, errors):
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append(f"{path}: frontmatter must start at the beginning of the file")
        return None
    parts = content.split("---", 2)
    if len(parts) != 3:
        errors.append(f"{path}: frontmatter closing delimiter is missing")
        return None
    try:
        data = yaml.safe_load(parts[1])
    except yaml.YAMLError as error:
        errors.append(f"{path}: invalid YAML frontmatter: {error}")
        return None
    if not isinstance(data, dict):
        errors.append(f"{path}: frontmatter must be a YAML object")
        return None
    return data


def _check_component_paths(plugin, root, errors):
    for field in ("agents", "skills", "commands"):
        paths = plugin.get(field)
        if isinstance(paths, str):
            paths = [paths]
        if not isinstance(paths, list):
            errors.append(f"plugin {field} must be a path or array of paths")
            continue
        for component in paths:
            if not isinstance(component, str):
                errors.append(f"plugin {field} entries must be strings")
                continue
            relative = Path(component)
            if relative.is_absolute() or ".." in relative.parts:
                errors.append(f"plugin {field} paths must stay inside the repository: {component}")
                continue
            target = root / relative
            if field == "agents" and not target.is_file():
                errors.append(f"plugin agent path must name an existing file: {component}")
            elif field == "skills" and not (target / "SKILL.md").is_file():
                errors.append(f"plugin skill path must contain SKILL.md: {component}")
            elif field == "commands" and not target.is_dir():
                errors.append(f"plugin command path must be an existing directory: {component}")


def _check_agent_frontmatter(path, errors):
    frontmatter = _load_frontmatter(path, errors)
    if frontmatter is None:
        return
    for field in ("name", "description", "model"):
        if not isinstance(frontmatter.get(field), str) or not frontmatter[field].strip():
            errors.append(f"{path}: missing non-empty {field} frontmatter")
    tools = frontmatter.get("tools")
    if not isinstance(tools, list) or not tools or any(not isinstance(tool, str) for tool in tools):
        errors.append(f"{path}: tools must be a non-empty YAML list of strings")


def validate_repository(root):
    """Return a list of validation failures for a repository root."""
    root = Path(root)
    errors = []

    for relative_path in REQUIRED_FILES:
        if not (root / relative_path).is_file():
            errors.append(f"missing required file: {relative_path}")
    if errors:
        return errors

    plugin = _load_json(root / ".claude-plugin/plugin.json", errors)
    marketplace = _load_json(root / ".claude-plugin/marketplace.json", errors)
    extension = _load_json(root / "gemini-extension.json", errors)
    if errors:
        return errors

    if not isinstance(plugin.get("name"), str) or not plugin["name"].strip():
        errors.append("plugin manifest must have a non-empty string name")
    _check_component_paths(plugin, root, errors)

    if marketplace.get("name") != "sales-deck-builder":
        errors.append("marketplace name must match the documented install command")
    entries = marketplace.get("plugins")
    if not isinstance(entries, list):
        errors.append("marketplace plugins must be an array")
        entries = []
    if any(not isinstance(entry, dict) for entry in entries):
        errors.append("marketplace plugin entries must be objects")
        entries = [entry for entry in entries if isinstance(entry, dict)]
    matching_entries = [entry for entry in entries if entry.get("name") == plugin.get("name")]
    if not matching_entries:
        errors.append("marketplace must list a plugin matching plugin.json name")
    for entry in matching_entries:
        source = entry.get("source")
        if not isinstance(source, str):
            errors.append("marketplace plugin source must be a relative path string")
        else:
            source_path = Path(source)
            if source_path.is_absolute() or ".." in source_path.parts or not (root / source_path).is_dir():
                errors.append(f"marketplace plugin source must resolve inside the repository: {source}")

    if extension.get("name") != EXPECTED_REPOSITORY_NAME:
        errors.append(f"Gemini extension name must be {EXPECTED_REPOSITORY_NAME}")
    if extension.get("contextFileName") != "GEMINI.md":
        errors.append("Gemini extension contextFileName must be GEMINI.md")

    for agent_name in AGENT_FILES:
        _check_agent_frontmatter(root / "agents" / agent_name, errors)

    skill_path = root / "skills/sales-deck-builder/SKILL.md"
    skill_frontmatter = _load_frontmatter(skill_path, errors)
    if skill_frontmatter is not None:
        if skill_frontmatter.get("name") != "sales-deck-builder":
            errors.append("skill frontmatter name must be sales-deck-builder")
        description = skill_frontmatter.get("description")
        if not isinstance(description, str) or not description.startswith("Use when "):
            errors.append("skill description must begin with 'Use when '")

    try:
        command = tomllib.loads((root / "commands/build-deck.toml").read_text(encoding="utf-8"))
        if not isinstance(command.get("prompt"), str) or not command["prompt"].strip():
            errors.append("Gemini command must define a non-empty prompt")
        if not isinstance(command.get("description"), str) or not command["description"].strip():
            errors.append("Gemini command must define a non-empty description")
    except (OSError, tomllib.TOMLDecodeError) as error:
        errors.append(f"commands/build-deck.toml: {error}")

    readme = (root / "README.md").read_text(encoding="utf-8")
    if "/plugin install sales-deck-builder@sales-deck-builder" not in readme:
        errors.append("README is missing the Claude plugin installation command")
    if "gemini extensions install https://github.com/SupratickDey/sales-deck-builder-skills" not in readme:
        errors.append("README is missing the Gemini extension installation command")

    render_script = root / "scripts/render_qa.sh"
    if not render_script.read_text(encoding="utf-8").startswith("#!/usr/bin/env bash\n"):
        errors.append("scripts/render_qa.sh must use a bash shebang")
    if not render_script.stat().st_mode & 0o111:
        errors.append("scripts/render_qa.sh must be executable")

    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    errors = validate_repository(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Repository assets valid: {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
