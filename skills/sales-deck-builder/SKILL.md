---
name: sales-deck-builder
description: Use when preparing a B2B sales, proposal, solution, or executive deck from product, prospect, technical, commercial, or brand source material.
---

# Sales Deck Builder

## Purpose and deliverable

Create a decision-focused, evidence-led sales presentation for a named audience and decision. The normal deliverable is an 8 to 15 slide, widescreen PowerPoint deck with native editable text, shapes, tables, and charts, plus a slide blueprint and a visual QA report.

The project-level instructions in `AGENTS.md` govern orchestration. This skill defines the production method and artifact quality. Use `references/layout-patterns.md` for slide geometry, `references/design-tokens.md` for presentation styling, and `references/qa-checklist.md` for acceptance.

## Workflow at a glance

| Phase | Required input | Required output | Stop condition |
|---|---|---|---|
| Intake | User brief and supplied material | `00_intake.md` | Missing decision-critical detail is clarified |
| Discovery | Only applicable source types | Structured discovery JSON | Each claim has evidence status and provenance |
| Narrative | Intake and discovery artifacts | `04_slide_blueprint.md` | User explicitly approves the blueprint |
| Build | Approved blueprint | `build_deck.py`, `05_deck_draft.pptx` | PowerPoint opens and editable elements remain native |
| Visual QA | Draft PPTX and rendered pages | `06_qa_report.json` | Every page is inspected; status is PASS or unresolved defects are reported |

Never skip the blueprint approval stop. Do not interpret silence, urgency, a previous deck, or approval of the project brief as approval of the slide blueprint.

## 1. Intake and workspace

Capture the following in `00_intake.md`:

1. Audience, roles, existing knowledge, and likely objections.
2. Decision or action sought, decision owner, and meeting context.
3. Offering, scope, product maturity, and the capabilities that may be represented.
4. Prospect or industry context and any named competitors.
5. Brand assets, tone, required terminology, and presentation length.
6. Source files, links, claims that must appear, and claims that must be excluded.
7. Anonymization, confidentiality, and data-handling requirements.
8. Unknowns, assumptions, and the date at which volatile evidence was checked.

Ask no more than five concise questions, and only when an answer materially changes the audience, decision, factual accuracy, or privacy boundary. If the user cannot answer, record a conservative assumption and label it in the blueprint. Do not ask questions already answered in supplied material.

Create `.deck-workspace/<project-slug>/` using a lowercase, URL-safe slug. Keep all project-specific intermediate and final files there. Preserve supplied source files; do not modify them. Pass agents artifact paths and the specific extraction question instead of copying full source material into their prompts.

## 2. Selective discovery

Run only the discovery stages triggered by the supplied inputs. Independent discovery may run in parallel when the host provides subagents; otherwise run codebase, prospect, and commercial analysis sequentially. Each specialist writes its assigned JSON before reporting completion.

### Codebase analysis

When a repository, local source tree, or architecture document is supplied, inspect the relevant source, tests, configuration, and documentation. Separate implemented behavior from planned behavior and marketing statements. Identify capabilities, integrations, deployment requirements, security controls, scale evidence, limitations, and operational dependencies. Translate each verified capability into a business outcome without implying a result that has not been measured.

Write `01_codebase_findings.json`. Cite file paths and line numbers for repository findings. Never copy secrets, credentials, personal data, or large source excerpts into the report.

### Prospect and market research

When a prospect, industry, or competitor is named or market pricing research is requested, research public, relevant sources. Prefer the prospect's own current materials for stated priorities and product lines, and authoritative sources for market or regulatory facts. Record source URL, page title, publication or access date when available, and the exact finding supported. Publicly visible brand colors require a direct source; do not guess hex values from an impression.

Label facts, estimates, and inferences separately. A likely pain point is a hypothesis until the prospect confirms it. Do not make unsupported claims about internal priorities, budgets, systems, or buying intent.

Write `02_prospect_research.json`.

### Commercial analysis

For B2B software pricing, use [Market and deployment pricing](references/market-pricing.md). Capture geographic priority, delivery model and workload. Research the preferred market first or perform a global scan when no preference is given. Pass competitor evidence to commercial analysis before calculating any benchmark. Use the guide to select units, distinguish SaaS, customer-cloud and on-premises costs, and document the recommendation.

When pricing inputs or a request for ROI/commercial slides are supplied, preserve the supplied amounts, currency, period, and scope. Separate one-time implementation from recurring fees; identify inclusions, exclusions, dependencies, volume assumptions, and expiry dates. Show calculation inputs and formulas so a buyer can reproduce them.

Do not invent a price, savings rate, productivity gain, payback period, or competitor price. When inputs are incomplete, use a value-assessment framework with required inputs and measurable outcomes instead of a fabricated ROI. Every external or estimated price comparison must carry a clear note that the comparison is indicative, source-dependent, and not a binding quote.

Write `03_commercial_model.json`.

### Discovery JSON contract

Each discovery file contains:

    {
      "status": "complete",
      "findings": [
        {
          "claim": "Short factual statement",
          "evidence": "Source excerpt summary or file path and line numbers",
          "source": "URL or repository path",
          "evidence_type": "verified_fact | estimate | inference",
          "confidence": "high | medium | low",
          "business_outcome": "Buyer-relevant implication"
        }
      ],
      "sources": [],
      "assumptions": [],
      "limitations": []
    }

Use an empty array when a section has no entries. Set `status` to `partial` when access or evidence is incomplete. A claim without traceable evidence belongs in `assumptions`, not `findings`.

## 3. Narrative and blueprint

Write an 8 to 15 slide narrative for the stated audience and decision. Use this consultative sequence where evidence supports it: audience context and priorities; problem and cost of inaction; proposed solution and architecture; capabilities and differentiation; proof; implementation roadmap; investment; decision and next steps. Omit or replace any section that lacks evidence or does not serve the decision. A gap is better than fabricated proof.

Use an action title on every slide. The title states the conclusion the audience should retain, not a category such as “Overview”, “Solution”, or “Roadmap”. Each slide has one main point and only the evidence needed to support it. Assign a layout from `references/layout-patterns.md`; adjacent slides must use different layouts.

Write `04_slide_blueprint.md` with these sections, in order:

1. **Audience and decision:** audience roles, decision sought, and meeting context.
2. **Narrative thesis:** one sentence describing the argument of the deck.
3. **Evidence boundary:** key verified facts, estimates, inferences, assumptions, source gaps, and privacy rules.
4. **Deck style:** record the deck-wide choices from [Design tokens](references/design-tokens.md), including any cover or divider variants.
5. **Slide plan:** one row per slide with slide number, action title, audience takeaway, concise on-slide copy, evidence/source IDs, assigned layout, proposed native visual, background treatment, and speaker-note context. For a picture, record the subject, its role, source or generation brief, intended crop, and text placement.
6. **Open decisions:** unresolved items that could materially change the deck.

Keep content slides to 35 to 50 words, excluding labels inside tables and diagrams. Count the action title and visible prose in the total. Keep speaker notes and sources out of the on-slide word count, but do not use notes to disguise missing visible evidence. Cite external research on the slide or in a readable source footer; keep detailed source URLs and qualifiers in speaker notes or a source appendix when necessary.

Show the complete blueprint to the user and wait for explicit approval. Incorporate requested changes and present the revised blueprint if the narrative, claims, or commercial model materially changes. Do not start slide engineering before approval.

## 4. PowerPoint construction

After approval, create `build_deck.py` and `05_deck_draft.pptx` in the project workspace. Build from the approved slide plan and Deck style. Define the chosen fonts, colours and recurring component styles once in the build script and apply them to every slide, including native chart labels and table cells. Use `scripts/pptx_helpers.py` for native cards, text, chevrons, badges, tables, and charts. Keep generated source readable and group it by slide or reusable layout function.

### Canvas and typography

- Set the canvas to 13.333 by 7.5 inches, widescreen 16:9.
- Keep text, data, and other foreground content at least 0.5 inch from each edge. Background fills and photographs may bleed to the slide edge.
- Use Arial, Calibri, or Helvetica only. Do not embed fonts.
- Slide titles: 24 to 28 pt. Body: 12 pt minimum. KPI callouts: 32 to 44 pt.
- Shorten text or change the layout when content does not fit. Never shrink type below the minimum to force a fit.

### Editable elements and density

Build diagrams, KPI cards, timelines, chevrons, tables, and charts as native PowerPoint shapes, tables, and chart objects. Do not flatten a slide, diagram, table, or chart into an image. Plan imagery as part of the story. On the opening or context slide, choose a recognizable object, product view, or scene that helps the buyer understand the work. For a slide about invoice exceptions, show the paperwork beside a native graphic that explains how cases are handled. On evidence-heavy slides, reserve a quiet field for the chart and its labels. Use imagery that complements the approved deck palette.

Use approved customer photography, assets licensed for the intended distribution, or an original illustrative image when the host supports generation. Record the asset origin and any credit in the slide notes. For a customer site, named person, or product screenshot presented as evidence, use verified material. When an image cannot be sourced, choose a native diagram and record the substitution in the blueprint. Place each photo as a separate embedded picture. Keep slide copy, labels, and data editable. Avoid SmartArt, 3D effects, custom embedded fonts, and complex effects that do not transfer reliably to Google Slides.

Choose the visual according to the relationship the buyer needs to understand. Use labeled nodes and connectors for a process, a shared scale for a comparison, and proportional segments for a measured split. For a time trend, category comparison, or budget split, use the chart selection table in `references/design-tokens.md`. Record the metric, units, reporting period, and data source in the blueprint. A row of text cards alone does not communicate flow or magnitude. When quantities are unknown, show the process without assigning widths or values.

Keep content slides to 35 to 50 words excluding table and diagram labels, and preserve at least 25 percent visual whitespace. Use native chart objects for quantitative comparisons. Label chart units, time periods, and series. Mark illustrative data visibly and never let it resemble measured customer performance.

## 5. Render and visual QA

Run `bash scripts/render_qa.sh <draft.pptx> <render-directory>` from the repository root. The script requires LibreOffice (`soffice`) and Poppler (`pdftoppm`). Open and inspect every rendered slide at presentation size; successful PDF conversion alone is not a visual pass.

Compare the full set of slide thumbnails against the approved Deck style, then inspect individual slides for deviations. Report material deviations as QA defects and recheck affected slides after repair. Review each page for clipping, overflow, collisions, off-canvas objects, font size, contrast, alignment, spacing, readability, word count, whitespace, evidence qualification, and consistency with the approved blueprint. Check the opening and closing slides especially for audience fit and a clear requested action. Check imported decks in PowerPoint and Google Slides when those applications are available; otherwise report that compatibility as unverified.

Write `06_qa_report.json` with this shape:

    {
      "status": "PASS",
      "iterations": 1,
      "slides_reviewed": 10,
      "defects": [],
      "limitations": []
    }

Each defect object contains `slide`, `severity` (`critical`, `major`, or `minor`), `category`, `description`, and a precise `fix_instruction`. Use `FAIL` when any defect remains that affects legibility, truthfulness, layout integrity, or the requested decision. Route defects to the slide engineer and rebuild. Allow at most three build-and-QA iterations total. If the third QA result still fails, stop and deliver the report with the unresolved defects clearly identified.

## 6. Delivery

Deliver the final PPTX, approved blueprint, QA JSON, and build script. State whether PowerPoint and Google Slides were actually checked. List material evidence gaps, estimates, assumptions, and unresolved defects. Do not call a draft final, claim a QA pass without inspecting each rendered page, or imply unverified compatibility.

## Quality rules

- Clean, human executive language; no emojis, marketing filler, or unsupported superlatives.
- No invented customers, testimonials, proof points, metrics, integrations, certifications, security assurances, pricing, or outcomes.
- Preserve user-provided anonymization and confidentiality instructions in every artifact, filename, note, and slide.
- Keep all generated project materials under `.deck-workspace/<project-slug>/` and never overwrite source material.
- Treat external and changing information as dated evidence, not timeless fact.
- Report failed or unavailable tools directly. Do not silently substitute an unverified manual process for a required check.
