# Sales Deck Builder

Turn a product brief, technical documentation, and pricing inputs into an editable PowerPoint for a specific buyer decision. Review the slide outline and its evidence before the workflow builds the deck.

[Chart gallery](#chart-gallery) · [B2B pricing](#b2b-pricing) · [Quick start](#quick-start) · [Example brief](#example-brief) · [What you receive](#what-you-receive) · [Development](#development)

![Photograph of clipped ledger paper next to a proportional bar chart. Of 100 illustrative invoices, 72 matched and 28 required exception handling.](docs/images/pilot-preview.png)

*An original illustrative photograph sets the scene. The stacked bar shows the share of invoices in each review path. Edit the chart data or replace the photo in PowerPoint.* [Download the editable slide](docs/examples/invoice-review.pptx).

## Chart gallery

[Download all three slides as an editable PowerPoint](docs/examples/chart-gallery.pptx). Each gallery slide demonstrates a different style option. For a client deck, the blueprint sets one theme, font hierarchy, palette and imagery treatment. The build and visual review use those choices throughout. Each chart has its own data sheet. The pictures are replaceable, and the sample data is illustrative.

### Modern technical brief · Line graph

![A mint line on charcoal shows beam drift dropping from 19 to 3 micrometres and then staying level. A photograph of an illuminated prism sits beside the graph.](docs/images/chart-modern.png)

### Classic executive report · Column chart

![A harbour engraving above a column chart comparing annual cargo volumes of 84, 61, and 46 thousand tonnes across three fictional terminals.](docs/images/chart-classic.png)

### Sales proposal · Budget breakdown

![A warehouse scanner photograph and a doughnut chart showing an illustrative pilot budget split between equipment at 50 percent, integration at 30 percent, and training at 20 percent.](docs/images/chart-sales.png)

## B2B pricing

Build a client proposal for vendor-hosted SaaS, software in the customer’s cloud, or an on-premises licence. Specify the buyer’s market first, or request a global competitor scan. The workflow compares offers at a common workload, selects appropriate billing units, and separates the seller invoice from infrastructure and operations paid by the buyer.

> Price two modules for 40 named users and 1,500 GB of monthly ingestion. Research India first, then compare global alternatives. Show year-one and renewal fees for SaaS and customer cloud, identify on-premises costs that need a quote, and cite the regional offers used.

![Illustrative SaaS rate card for India. Two modules with seat and ingestion allowances cost INR 28,000 monthly at the sample workload, or INR 396,000 in year one including setup, before tax.](docs/images/market-pricing.png)

The example uses fictional rates. A live proposal records competitor sources, dates, commercial terms, and gaps before recommending a price. [Download the editable pricing example](docs/examples/market-pricing.pptx) · [Read the pricing guide](skills/sales-deck-builder/references/market-pricing.md).

## Quick start

Clone the repository so the build and rendering tools are available in your workspace. Use Python 3.11 or later. For visual review, install LibreOffice and Poppler and make sure `soffice` and `pdftoppm` are on your path.

```sh
git clone https://github.com/SupratickDey/sales-deck-builder-skills.git
cd sales-deck-builder-skills
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

Start your preferred client from this checkout with the environment active.

| Client | Install | Start a deck |
| --- | --- | --- |
| Claude Code | Run the two plugin commands below in a session | `/sales-deck-builder:build-deck` |
| Gemini CLI | Run the extension command below in a terminal, then restart the client | `/build-deck` |
| Other clients with skill discovery | Use the workspace instructions or link the skill below | Ask to use `sales-deck-builder` |

**Claude Code**

```text
/plugin marketplace add SupratickDey/sales-deck-builder-skills
/plugin install sales-deck-builder@sales-deck-builder
```

**Gemini CLI**

```sh
gemini extensions install https://github.com/SupratickDey/sales-deck-builder-skills
```

**Workspace or user skill**

Clients that read [AGENTS.md](AGENTS.md) can use the workflow directly from this checkout. To enable discovery for the current user, link the skill from the repository root, then start a new session. Keep the checkout available for its Python helpers and rendering script.

```sh
mkdir -p ~/.agents/skills
ln -s "$PWD/skills/sales-deck-builder" ~/.agents/skills/
```

For Claude Projects or Gemini Gems, upload the [workflow](skills/sales-deck-builder/SKILL.md), relevant [agent roles](agents/), and [design references](skills/sales-deck-builder/references/) as project knowledge. Use the web session to develop the blueprint and the local checkout to generate and render the presentation.

## Example brief

> Prepare an eight-slide proposal for our finance operations director. The decision is whether to pilot invoice review in one queue. Use the attached process map and product brief. We have no measured savings yet. Show how we would measure review time and rework during the pilot. Keep supplier names anonymous.

The first review gives you slide titles, proposed visuals, and sources. Correct the argument or approve the blueprint. When pricing or performance evidence is missing, the workflow records the gap and can propose a measurement plan.

## What you receive

Project files stay together in `.deck-workspace/<project-slug>/`.

| Artifact | What to review or reuse |
| --- | --- |
| Intake and discovery notes | Audience, decision, and findings from the supplied technical, prospect, or commercial sources |
| `04_slide_blueprint.md` and `04_approval.json` | The argument slide by slide and the record of the version you approved |
| `05_deck_draft.pptx` and `build_deck.py` | A widescreen deck with editable text, diagrams, tables, and charts, plus its rebuild script |
| `06_qa_report.json` | Slide-level findings, fixes, and any remaining defects or compatibility limits |

Visual review covers each rendered page. The workflow allows up to three build and review rounds. The QA report records which presentation applications were actually checked.

## Development

Activate the virtual environment, then install development dependencies and run the repository checks.

```sh
make install
make check
claude plugin validate .
```

Edit specialist prompts in [agents/](agents/), then run `python scripts/sync_claude_agents.py` to refresh the Claude versions. To validate a particular deck visually, run the renderer and inspect the exported pages.

```sh
bash scripts/render_qa.sh path/to/deck.pptx path/to/rendered-slides
```

[Workflow rules](skills/sales-deck-builder/SKILL.md) · [Slide layouts](skills/sales-deck-builder/references/layout-patterns.md) · [Design tokens](skills/sales-deck-builder/references/design-tokens.md) · [QA checklist](skills/sales-deck-builder/references/qa-checklist.md)
