# Enxoo brand — template, not active

Word and PowerPoint output uses the example brand `presales-handbook` until an Enxoo brand
folder exists under `skills/brand/brands/`. The brand skill recommends any company folder it
finds there, so the template is kept here until its values are approved.

## Activate

1. Copy `brand.template.json` to `skills/brand/brands/enxoo/brand.json`.
2. Replace every `TODO` with the value from the official Enxoo brand guide.
   Colours are six-character hex codes without `#`.
3. Add the logo files to `skills/brand/brands/enxoo/assets/` using the file names listed in
   the `assets` block, or change the paths there.
4. Check that no `TODO` is left: `grep -c TODO skills/brand/brands/enxoo/brand.json` must print `0`.
5. Raise `version` in `.claude-plugin/plugin.json` and merge.
6. In a chat, say: "use the enxoo brand".

## Why the values are empty

No approved colour, font or logo was available when this layer was created, and none was
guessed. A wrong colour in a customer document is worse than the example brand.
