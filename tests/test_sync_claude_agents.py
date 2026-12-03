import unittest

from scripts.sync_claude_agents import render_claude_agent


class SyncClaudeAgentsTests(unittest.TestCase):
    def test_converts_gemini_tool_names_and_preserves_prompt_body(self):
        source = """---
name: example
description: Example specialist.
tools:
  - read_file
  - grep_search
  - run_shell_command
model: inherit
---

Read the source and report verified findings.
"""

        result = render_claude_agent(source)

        self.assertIn("tools: Read, Grep, Bash", result)
        self.assertTrue(result.endswith("Read the source and report verified findings.\n"))

    def test_rejects_unmapped_gemini_tool_names(self):
        source = """---
name: example
description: Example specialist.
tools:
  - unknown_tool
model: inherit
---
Prompt.
"""

        with self.assertRaises(ValueError):
            render_claude_agent(source)


if __name__ == "__main__":
    unittest.main()
