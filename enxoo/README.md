# Enxoo layer

Everything that is specific to this fork lives in this folder, so the rest of the repository
stays identical to the original (`hangljoe/AI-PreSales-Skills`) and updates from it merge cleanly.

The skills and commands themselves stay vendor-neutral. Enxoo context reaches them through the
templates below, not through edits to the skills.

## Structure

```
enxoo/
├── README.md                          ← this file
├── setup_local.py                     ← checks tools, stores the deals library, creates a deal folder
├── prompts/
│   └── status-checks.md               ← read-only prompts to check install, setup, fork, brand, deal
├── templates/
│   ├── about-us.md                    ← "About us" block: what Enxoo sells (fill once)
│   ├── project-instructions.md        ← instructions for one deal project
│   ├── deal-folder/
│   │   └── README.md                  ← index placed in every new deal folder
│   └── brand/
│       ├── README.md                  ← where the Enxoo brand lives, source, known gap
│       └── brand.template.json        ← original empty template, kept for reference
└── config/
    ├── discovery-transformer.example.json   ← where the deals library lives
    ├── claude-code-settings.example.json    ← install for one person or one project
    └── managed-settings.example.json        ← install for the whole team (admin)
```

Related files outside this folder:

| File | Purpose |
|------|---------|
| `INSTALL.md` | Installation and configuration steps for this fork. |
| `enxoo/setup_local.py` | Checks the local tools, writes the deals-library setting, creates a deal folder. |
| `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | Point at this fork. Marketplace name: `enxoo-presales`. |

## What is filled and what is not

| Item | State |
|------|-------|
| Repository structure, install steps, configuration examples | Done |
| Deal folder layout and setup script | Done |
| `about-us.md` | Company line filled. Products, differentiators and competitors are marked `TODO`. |
| Enxoo brand | Active in `skills/brand/brands/enxoo/`, from the Enxoo Design System v2. Website is a placeholder; generators still force bold and capitals (see `templates/brand/README.md`). |

Nothing marked `TODO` was guessed. Fill it from an approved Enxoo source.

## Rules for this layer

- Never commit customer data, deal notes or security answers. Deal folders live outside the repository.
- Keep Enxoo-specific text in `enxoo/` and the Enxoo brand folders (`skills/brand/brands/enxoo/`, `skills/pptx-generator/brands/enxoo/`, `skills/docx-generator/brands/enxoo/`).
- After any change run `python3 scripts/desc_budget.py` and `python3 enxoo/setup_local.py --self-test`.
- Raise `version` in `.claude-plugin/plugin.json` with every release; updates only apply when it increases.
