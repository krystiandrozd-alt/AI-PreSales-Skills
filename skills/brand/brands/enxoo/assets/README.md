The Enxoo logo, exported vector for vector from the Figma `Logo` component (file `Enxoo`, Brand section). Never redraw, retype or recolour it. **File names describe the ink**: `-color` is the four-facet artwork with a navy wordmark, `-mono-dark` is dark ink, `-mono-light` is light ink.

| File | Ink | Put it on |
| --- | --- | --- |
| `enxoo-horizontal-color.svg` | navy wordmark `#20204d`, four-facet mark | White and light surfaces that never switch mode: light slides, web pages, print, email headers. The default. |
| `enxoo-stacked-color.svg` | same | Centred layouts on light surfaces. |
| `enxoo-mark-color.svg` | four facets | Favicon, avatar, collapsed nav, any space too tight for words. |
| `enxoo-horizontal-mono-dark.svg` | dark ink `#20204d` | Light mode of anything that can switch mode (product UI); one-ink print. |
| `enxoo-horizontal-mono-light.svg` | light ink `#ebebff` | **Every dark surface**: dark slides, dark mode, Navy and Midnight backgrounds, over a photo. |
| `enxoo-stacked-mono-dark.svg` / `-mono-light.svg` | dark / light ink | Centred layouts, same rule. |
| `enxoo-mark-mono-dark.svg` / `-mono-light.svg` | dark / light ink | Icon-only placements, same rule. |

The one rule: **dark background, light ink** (`-mono-light`). The Colour files have a navy wordmark and never go on a dark background. In a page that switches mode, inline the SVG with `fill="var(--surface-inverse)"` or swap the file with the mode. Size is the rendered height: 20, 24, 32, 48, 96 (64 on slides). Never stretch, recolour, outline, shadow or set the wordmark in live type.
