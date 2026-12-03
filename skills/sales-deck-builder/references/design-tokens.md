# Design Tokens and Compatibility

## Visual style in the blueprint

Record one **Deck style** section in the blueprint. Start from the user’s selected brand or template. If it specifies an unsupported font, name the closest permitted substitute. When no brand is supplied, use Arial and the neutral palette below. Choose a direction appropriate to the audience and apply it through the appendix.

| Decision | Record once and reuse |
| --- | --- |
| Typography | Family, point size and weight for titles, body, KPIs, chart labels and sources. |
| Colour | Exact hex values for backgrounds, text, accents and status. Assign recurring data series by name so their colours remain stable when category order changes. Use labels or symbols alongside colour. |
| Layout and components | Title and footer anchors, grid, spacing, table headers, borders and icon treatment. Vary the composition with the content. Keep repeated elements aligned. |
| Images and backgrounds | Photo or illustration treatment, crops and permitted background variants. Define any cover or section-divider variation here. Keep evidence screenshots and logos faithful to their sources. |

For example, an unbranded executive deck could use Arial Bold 26 pt for titles, Arial 16 pt for body, 12 pt for sources, a white canvas and blue for the proposed option. When that option reappears in a pricing table or appendix chart, use the same blue and label. A chart type or topic change alone is no reason to change the visual style.

## Canvas and safe area
- Widescreen 16:9: 13.333 x 7.5 in.
- Outer margins: minimum 0.5 in; preferred content bounds x=0.65..12.68 and y=0.55..6.95.
- Use a consistent footer baseline. Keep at least 25 percent of each slide visually open.

## Type
- Fonts: Arial, Calibri, or Helvetica only. Do not embed fonts.
- Slide titles: 24 to 28 pt, preferably one line and no smaller than 24 pt.
- Body: 12 pt minimum. Labels and sources: 12 pt minimum where feasible; shorten text rather than shrink it.
- KPI callouts: 32 to 44 pt.
- Use regular and bold weights only. Keep hierarchy to title, section/metric, body, and source.

## Color
Start with one restrained palette and maintain contrast. Example neutral palette:
- Ink: `#17212B`
- Slate: `#536273`
- Canvas: `#FFFFFF`
- Panel: `#F2F5F7`
- Border: `#D7DEE5`
- Accent blue: `#1769AA`
- Accent teal: `#0D7A75`
- Warning: `#A85D00`
- Risk: `#A83232`

Use brand colors only when supplied or reliably sourced. Keep text contrast at least 4.5:1 for normal text and 3:1 for large text. Do not use color alone to encode meaning.

## Pictures and backgrounds

Choose a subject the audience would recognize in its own work. A detail such as a creased ledger, a loading bay, or a physical instrument can establish context without a stock meeting photo. For a split composition, crop the photo to fill its panel while preserving proportions. Keep the focal point in frame and choose photographs whose colours complement the approved background and accent.

For a photographic cover, look for quiet negative space beside the subject. If the image has mixed light and dark detail behind the title, place the title on a solid field or move it outside the photo. For tables and dense charts, use a plain background. Embed the picture at sufficient resolution for its displayed size and describe its purpose in the alt text.

## Match the chart to the question

| Buyer question | Chart and safeguards | Example art direction |
| --- | --- | --- |
| When does a reading stabilize? | Use a line graph for ordered observations. Label time intervals and measurement units. Show gaps where readings are missing. | **Modern technical brief.** Pair a dark canvas and one luminous series with a close photograph of the instrument. Keep grid lines visible and subdued. |
| Which site handles more volume? | Use columns for comparable categories. Start the value axis at zero and use the same reporting period for every site. Label the values when exact differences matter. | **Classic executive report.** Use an ivory field, restrained ink colors and a shallow engraving or documentary image above the analysis. |
| How will the pilot budget be spent? | Use a doughnut for a few nonnegative parts of one known total. State currency, total and category amounts beside the chart. Switch to bars when many categories or small differences make the shares hard to read. | **Sales proposal.** Pair a photograph of the proposed work with a single investment figure and a specific decision. Distinguish an illustrative budget from a quote. |

Choose a consistent visual style across a client deck. The analytical question determines the chart type on each slide. Store the values in a native PowerPoint chart and verify any separate labels against its workbook after edits.

## Spacing and shapes
- Base increments: 0.08 in fine, 0.16 in compact, 0.24 in standard, 0.4 in section spacing.
- Use simple rectangles, rounded rectangles, straight connectors, and restrained chevrons.
- Maintain 0.15 in minimum internal padding for small badges and 0.25 to 0.35 in for cards.
- Use consistent line weights, corner radii, and alignment. Avoid decorative shadows and 3D effects.

## PowerPoint and Google Slides guardrails
- Use native text boxes, vector shapes, tables, and native chart objects. Do not flatten slides or diagrams into static images.
- Avoid PowerPoint SmartArt, 3D effects, custom embedded fonts, unsupported SVG, and complex transparency stacks.
- Prefer simple geometry and standard chart types. Recheck imported slides in Google Slides because rendering can vary across applications.
- Set the slide size explicitly to 13.333 x 7.5 inches. Keep text in safe bounds and use explicit font sizes.

## Density and tone
- Maximum 35 to 50 words per content slide, excluding table and diagram labels.
- Preserve at least 25 to 30 percent whitespace.
- Use takeaway titles and concrete claims tied to evidence. Keep prose human and executive, with no emojis or marketing filler.
