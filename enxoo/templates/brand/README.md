# Enxoo brand — active

The Enxoo brand is installed in the plugin. Word and PowerPoint output uses it when you ask for
"the enxoo brand"; the brand skill also suggests it because it is the only company brand.

## Where the brand lives

| File | Content |
|------|---------|
| `skills/brand/brands/enxoo/brand.json` | Colours, fonts, footer, logo paths, deck and document settings |
| `skills/brand/brands/enxoo/assets/` | Logo files copied unchanged from the design system, plus PNG versions at 512 px height |
| `skills/pptx-generator/brands/enxoo/config.json` | Deck output folder `output/enxoo` |
| `skills/pptx-generator/brands/enxoo/tone-of-voice.md` | Enxoo voice and slide rules for decks |
| `skills/docx-generator/brands/enxoo/tone-of-voice.md` | Enxoo voice and colour use for Word documents |

## Source

Enxoo Design System v2, snapshot 15 October 2026: the slide colour table, the light-mode tokens,
the logo README and the voice guide. `brand.json` lists in `_notes` the few values the design
system does not state and how they were chosen. `website` is still a placeholder.

## Known gap

The Word generator, the PowerPoint cookbook and the OSD template hard-code bold headings and
upper-case table headers. The Enxoo design system allows one weight (400) and sentence case
only. Until those generators read the weights from `brand.json`, Enxoo documents will show bold
headings and capitalised table headers.

## Fonts

Install Gabarito, Inter Tight and Instrument Serif (Google Fonts) on every machine that
generates or opens the files. Without them Word and PowerPoint use Arial.

## Updating the brand

When the design system changes, update the values in `brand.json` and the logo files, check
that no `TODO` or wrong path is left, raise `version` in `.claude-plugin/plugin.json` and merge.

`brand.template.json` in this folder is the original empty template, kept for reference.
