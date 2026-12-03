---
name: build-deck
description: Build an executive sales deck through discovery, blueprint approval, PowerPoint generation, and visual QA.
argument-hint: "<product, audience, goal, source files, brand, privacy constraints>"
---

Use the `sales-deck-builder` skill and coordinate the full workflow in `AGENTS.md`.

1. Confirm intake and create `.deck-workspace/<project-slug>/`.
2. Run applicable discovery agents and save their structured outputs there.
3. Produce `04_slide_blueprint.md` and show it to the user. Stop until they explicitly approve it.
4. Build `05_deck_draft.pptx` with native editable elements, render and inspect every slide, and run no more than three build/QA iterations.
5. Deliver the PPTX, blueprint, and QA report, and state evidence gaps or remaining defects.

User inputs: $ARGUMENTS
