# Sales Deck Builder

Use this file as the universal entrypoint for workspace agents. Follow `skills/sales-deck-builder/SKILL.md` and its references for all deck work.

## Objective
Create an 8 to 15 slide executive sales presentation from user-provided evidence, with native editable PowerPoint elements and a consultative narrative. Do not invent company facts, customer results, pricing, benchmarks, or claims.

## Orchestration
1. Collect the audience, decision goal, product or service context, brand direction, source material, and anonymization requirements. Ask no more than five targeted questions, and only when essential information is missing.
2. Create `.deck-workspace/<project-slug>/` and keep exchanged artifacts there. Use `00_intake.md`, applicable discovery JSON files, `04_slide_blueprint.md`, `04_approval.json`, `build_deck.py`, `05_deck_draft.pptx`, and `06_qa_report.json`. Keep bulky findings out of agent handoffs; pass paths and concise summaries.
3. Invoke `codebase-analyst` when a local path, repository, or architecture documents are supplied; `web-researcher` for named prospects, competitors, or requested market pricing research; and `commercial-strategist` for pricing, deployment economics or ROI. When the commercial model depends on research, pass the finished market findings to the strategist first. Run independent discovery in parallel when the host supports subagents; otherwise use codebase, web, commercial order.
4. Have `story-architect` create `04_slide_blueprint.md`, including sources, assumptions, slide action titles, key content, and layout assignments. Present it to the user and wait for explicit approval before building. Record the approved blueprint SHA-256 and approval timestamp in `04_approval.json`.
5. Have `slide-engineer` generate the PPTX from the approved blueprint. Have `visual-qa` render and inspect it, then route precise fixes to slide-engineer. Allow at most three build/QA iterations. Stop and report remaining defects if it still fails.
6. Deliver the PPTX, approved blueprint, approval record, QA report, and build script locations. State any unverified claims, missing evidence, and compatibility limits.

## Shared workspace and evidence
Use only `.deck-workspace/<project-slug>/` for project-specific exchanged files. Preserve input sources. Each finding must distinguish verified fact, estimate, and inference, and include a source or state that no source was supplied. Apply the user's anonymization rules to all generated artifacts.

## Non-negotiable deck rules
- 16:9 widescreen canvas, 13.333 by 7.5 inches, with at least 0.5 inch margins for foreground content. Background fills and photos may extend to the edge.
- Use native PowerPoint objects for text and information graphics. Embed photographs as separate pictures and record their origin. Do not render a whole slide or diagram as an image.
- Apply one Deck style from the approved blueprint to every slide and QA repair. Discovery agents supply source material. The story architect specifies the design, the engineer applies it, and visual QA checks the complete deck against it.
- Use Arial, Calibri, or Helvetica. Titles 24 to 28 pt, body text at least 12 pt, KPI callouts 32 to 44 pt.
- Keep content slides to 35 to 50 words excluding table and diagram labels; preserve at least 25 percent whitespace.
- Use action titles, a clean executive tone, no emojis, no fluff, and no unsupported claims.
- Use layouts from `skills/sales-deck-builder/references/layout-patterns.md`; adjacent slides must not repeat a layout.
- Obtain human approval of the blueprint before generating a deck. Never treat silence as approval.
