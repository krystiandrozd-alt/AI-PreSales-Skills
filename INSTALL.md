# Install and configure — Enxoo fork

This fork installs as the same plugin (`presales`), so every command stays `/presales:...`.
Only the marketplace name differs: **`enxoo-presales`** instead of `presales-handbook`.

Time needed: about 15 minutes. Steps 1–3 give a working install. Steps 4–7 configure it.

## Before you start

| You need | Why |
|----------|-----|
| A paid Claude plan (Pro, Max, Team or Enterprise) | Required for Claude Code and plugins |
| Claude Code (terminal) or the Claude Desktop app | Where the plugin runs |
| Access to `github.com/krystiandrozd-alt/AI-PreSales-Skills` | Source of the plugin |

## Step 1 — Remove the original, if it is installed

Two copies with the same plugin name cause confusion about which one answers.

```
/plugin uninstall presales@presales-handbook
```

Skip this step if you never installed the original.

## Step 2 — Add this fork

In Claude Code, one line at a time:

```
/plugin marketplace add krystiandrozd-alt/AI-PreSales-Skills
/plugin install presales@enxoo-presales
```

Restart Claude Code when asked.

Desktop app: **+** next to the message box → **Plugins** → **Add plugin** → add the marketplace
`krystiandrozd-alt/AI-PreSales-Skills` → install **AI PreSales Skills**.

## Step 3 — Check it works

```
/presales:guide
```

You should see a router that asks what you are working on.

## Step 4 — Install the local tools (only for file output)

Everything works without these except the items in the right-hand column.

| Tool | Needed for | Install |
|------|-----------|---------|
| uv | Word, PowerPoint, Excel, diagrams, file conversion | https://docs.astral.sh/uv/getting-started/installation/ |
| LibreOffice | Finishing the Opportunity Scoping Document (OSD) Word file | https://www.libreoffice.org/download/ |
| Chromium (through Playwright) | Diagram images | Claude runs `playwright install chromium` on the first diagram |

Then get a local copy of the repository and run the check:

```
git clone https://github.com/krystiandrozd-alt/AI-PreSales-Skills
cd AI-PreSales-Skills
uv run enxoo/setup_local.py check
```

Each line reads `OK` or `MISSING` with the reason. If Python is installed, `python enxoo/setup_local.py check` does the same.

## Step 5 — Set the deals library

The deals library is one folder on your computer with one sub-folder per customer. A synced
OneDrive or Google Drive folder works if it is available offline.

```
uv run enxoo/setup_local.py config --deals-root "C:/Users/<you>/OneDrive/Deals"
```

This creates the folder if needed and stores its path in
`%USERPROFILE%\.claude\discovery-transformer.json` (macOS and Linux: `~/.claude/discovery-transformer.json`).
The transcript, scoping and OSD skills read that file.

## Step 6 — Fill the About us block

Open `enxoo/templates/about-us.md` and replace every `TODO` with approved Enxoo text:
products, differentiators, competitors, references you may name. The skills repeat this text
in customer-facing material, so do not leave a guess in place.

Commit the filled file to the fork so the whole team gets the same text.

## Step 7 — Create your first deal folder

```
uv run enxoo/setup_local.py new-deal --account "Acme Telecom" --deal "Wholesale CPQ"
```

Result:

```
<Deals library>/
└── Acme Telecom/
    └── Acme Telecom - Wholesale CPQ/
        ├── README.md                  ← which command writes which file
        ├── project-instructions.md    ← paste into the Claude Project for this deal
        ├── 20_sales_discovery/
        ├── 30_functional_discovery/
        ├── 40_meetings_and_demos/     ← call transcripts go here
        ├── 50_commercial/
        ├── opportunity_artifacts/
        └── rfx/
```

Running the command again never overwrites a file. A good first workflow: `/presales:discovery:prep`.

## Optional — second brain

```
/presales:brain:setup
```

Guided setup of the daily and weekly loop in a folder of your choice.

## Optional — Enxoo brand

The Enxoo brand is installed (colours, fonts, logos and tone of voice from the Enxoo Design System v2).
Say "use the enxoo brand" when you ask for a deck or a Word document. Install the fonts Gabarito,
Inter Tight and Instrument Serif first; otherwise Arial is used. Details and the known gap: `enxoo/templates/brand/README.md`.

## Optional — install without typing commands

Copy `enxoo/config/claude-code-settings.example.json` into your Claude Code settings file
(`~/.claude/settings.json` for one person, `.claude/settings.json` inside a project folder for
everyone who opens that project).

## Team rollout (admin)

On Claude Team or Enterprise an admin can switch the plugin on for everyone:
**claude.ai → Organization settings → Claude Code → Managed settings**, then paste
`enxoo/config/managed-settings.example.json`.

A private fork needs each user to have GitHub access to it.

## Check the status

Read-only prompts to paste into Claude Code: `enxoo/prompts/status-checks.md`.
Prompt 6 gives one report covering installation, local setup, fork and brand.

## Update and remove

```
/plugin update presales@enxoo-presales
/plugin uninstall presales@enxoo-presales
```

An update is only picked up when `version` in `.claude-plugin/plugin.json` has increased.

## Getting changes from the original

```
git remote add upstream https://github.com/hangljoe/AI-PreSales-Skills
git fetch upstream
git merge upstream/main
```

Expect conflicts only in the files this fork changed: the two manifests in `.claude-plugin/`,
`CHANGELOG.md`, `CLAUDE.md`, `STACK.md` and the first lines of `README.md`. Keep the fork's
marketplace name and repository address, and set `version` higher than both sides.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `/presales:...` commands do not appear | Restart Claude Code. Check `/plugin` → **Installed**. |
| "Marketplace not found" | Check the spelling `krystiandrozd-alt/AI-PreSales-Skills` and your GitHub access. |
| Commands answer from the original, not the fork | Step 1 was skipped. Uninstall `presales@presales-handbook`. |
| Word or PowerPoint files are not created | Install uv (step 4). |
| A transcript lands in the wrong folder | Run `check`; the deals library setting must be `OK`. Account and deal names must not start with `_` or a digit. |
| Output is generic | The About us block still has `TODO` entries (step 6). |
