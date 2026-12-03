# Pre-delivery QA Checklist

## Narrative and evidence
- [ ] Blueprint has 8 to 15 slides and follows a coherent consultative arc.
- [ ] Every title is an action title that states the slide's takeaway.
- [ ] Adjacent slides use different layouts.
- [ ] Factual claims trace to supplied or cited evidence; inference and estimates are labeled.
- [ ] ROI, pricing, benchmarks, and case-study outcomes include source, period, scope, and qualification.
- [ ] External or estimated pricing comparisons include a clear disclaimer.
- [ ] Anonymization rules are applied to slide content, notes, filenames, and workspace artifacts.

## Compatibility and construction
- [ ] Canvas is 13.333 x 7.5 inches and foreground content respects 0.5 inch minimum outer margins. Only photos and background fills may bleed to the edge.
- [ ] Diagrams, cards, timelines, tables, and charts are native editable PowerPoint elements.
- [ ] No slide or diagram is flattened to an image; no SmartArt, 3D effects, or embedded fonts.
- [ ] Fonts are Arial, Calibri, or Helvetica.
- [ ] Titles are 24 to 28 pt, body is at least 12 pt, and KPI callouts are 32 to 44 pt.
- [ ] Imported deck remains usable in PowerPoint and Google Slides; known rendering differences are reported.

## Visual inspection
- [ ] Compare the whole deck in thumbnail view against the approved Deck style. Check repeated components at full size, including chart labels, series colours, table headers and footers. A repeated series keeps its colour and meaning across slides. Record material drift as a defect and verify the repair wherever that component appears.
- [ ] Every slide is rendered and reviewed at presentation size.
- [ ] No clipped text, overflow, unintended overlap, hidden content, or off-canvas objects.
- [ ] Alignment, spacing, margins, typography, and repeated components are consistent.
- [ ] Each planned photograph is embedded and replaceable. Check its crop, proportions, focal point, credit, and alt text. At thumbnail size, check that the subject and main takeaway are distinct. At full size, inspect the picture for pixelation, accidental identifiers, or misleading detail.
- [ ] Text/background contrast is adequate; meaning does not rely on color alone.
- [ ] Content slides stay within 35 to 50 words excluding tables and diagrams.
- [ ] At least 25 percent whitespace remains; no slide feels crowded.
- [ ] Sources and footnotes remain readable and inside safe bounds.
- [ ] Final slide has a specific next action, owner, and timing when known.

## QA report shape
Write JSON with `status` (`PASS` or `FAIL`), `iterations`, `slides_reviewed`, `defects` (array of objects containing `slide`, `severity`, `category`, `description`, and `fix_instruction`), and `limitations`. A successful render alone is not a visual pass; include findings from visual inspection.
