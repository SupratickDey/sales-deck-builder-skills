"""Generate Claude Code agent definitions from the canonical Gemini agent prompts."""
import argparse
import json
import sys
from pathlib import Path

import yaml

TOOL_MAP = {
    "read_file": "Read",
    "write_file": "Write",
    "edit_file": "Edit",
    "grep_search": "Grep",
    "list_directory": "Glob",
    "run_shell_command": "Bash",
    "google_web_search": "WebSearch",
    "web_fetch": "WebFetch",
}


def render_claude_agent(content):
    """Translate shared prompt frontmatter to Claude's tool names."""
    parts = content.split("---", 2)
    if len(parts) != 3 or not content.startswith("---\n"):
        raise ValueError("agent file must have YAML frontmatter")
    try:
        metadata = yaml.safe_load(parts[1])
    except yaml.YAMLError as error:
        raise ValueError(f"invalid agent YAML: {error}") from error
    if not isinstance(metadata, dict):
        raise TypeError("agent frontmatter must be a YAML object")
    tools = metadata.get("tools")
    if not isinstance(tools, list) or not tools:
        raise ValueError("agent tools must be a non-empty YAML list")
    try:
        claude_tools = list(dict.fromkeys(TOOL_MAP[tool] for tool in tools))
    except KeyError as error:
        raise ValueError(f"no Claude tool mapping for {error.args[0]}") from error
    for field in ("name", "description", "model"):
        if not isinstance(metadata.get(field), str) or not metadata[field].strip():
            raise ValueError(f"agent metadata is missing {field}")

    header = [
        "---",
        f"name: {json.dumps(metadata['name'])}",
        f"description: {json.dumps(metadata['description'])}",
        f"tools: {', '.join(claude_tools)}",
        f"model: {json.dumps(metadata['model'])}",
        "---",
    ]
    return "\n".join(header) + parts[2]


def sync_agents(root, *, check=False):
    """Generate agent files, or return paths that are missing or out of date."""
    root = Path(root)
    source_dir = root / "agents"
    target_dir = root / "claude-agents"
    target_dir.mkdir(parents=True, exist_ok=True)
    stale = []
    source_files = sorted(source_dir.glob("*.md"))
    if not source_files:
        raise ValueError(f"no source agents found in {source_dir}")
    expected_targets = set()
    for source in source_files:
        target = target_dir / source.name
        expected_targets.add(target)
        expected = render_claude_agent(source.read_text(encoding="utf-8"))
        if check:
            if not target.is_file() or target.read_text(encoding="utf-8") != expected:
                stale.append(target)
        else:
            target.write_text(expected, encoding="utf-8")
    if check:
        stale.extend(path for path in target_dir.glob("*.md") if path not in expected_targets)
    return stale


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated Claude agents are stale")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        stale = sync_agents(args.root, check=args.check)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    if stale:
        for path in stale:
            print(f"ERROR: missing or stale generated agent: {path}")
        print("Run python scripts/sync_claude_agents.py to regenerate Claude definitions.")
        return 1
    action = "Generated" if not args.check else "Generated Claude agents are current"
    print(action)
    return 0


if __name__ == "__main__":
    sys.exit(main())
