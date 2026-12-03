# Sales Deck Builder for Gemini CLI

When asked to create a sales deck, follow `AGENTS.md` and `skills/sales-deck-builder/SKILL.md`. The skill contains the shared workflow, artifact contracts, layout and design rules, and QA criteria.

Use `.deck-workspace/<project-slug>/` for project artifacts. Ask at most five targeted questions if essential audience, decision goal, brand direction, source material, or anonymization details are missing. Produce and show `04_slide_blueprint.md` for explicit approval before building. Use agents only when the runtime exposes them; otherwise perform the same stages sequentially. Do not claim unsupported facts or silently treat assumptions as verified.

Gemini CLI loads this file as extension context. It discovers the reusable skill under `skills/`, extension subagents under `agents/`, and TOML slash commands under `commands/`. Subagent support is a preview feature; the main agent should use the sequential fallback when delegation is unavailable.
