# {{ACCOUNT}} · {{DEAL}} — deal folder

Created {{DATE}}. Files appear here as you run the commands; nothing is created empty.

## Sub-folders

| Folder | What goes in |
|--------|--------------|
| `20_sales_discovery/` | Commercial discovery notes and MEDDPICC material |
| `30_functional_discovery/` | Functional and technical discovery, questionnaires |
| `40_meetings_and_demos/` | Call transcripts (`.vtt`), meeting summaries, demo material |
| `50_commercial/` | Proposal, ROI case, pricing and negotiation material |
| `opportunity_artifacts/` | Opportunity Scoping Document (OSD), architecture, handover |
| `rfx/` | RFI / RFP / RFQ documents and responses |

## Which command writes which file

| File | Command or phrase |
|------|-------------------|
| `01_account-brief.md` | `/presales:account:brief [account]` |
| `01a_buying-journey.md` | `/presales:account:journey [account]` |
| `02_discovery-notes.md` | `/presales:discovery:summary` |
| `02a_meddpicc-score.md` | `/presales:discovery:qualify` |
| `02b_stakeholder-map.md` | `/presales:account:stakeholders` |
| `03_mutual-action-plan.md` | `/presales:account:map` |
| `04_pain-to-value.md` | `/presales:value:pain-to-value` |
| `04a_roi-case.md` | `/presales:value:roi-case` |
| `04b_requirement-fit.md` | say "map their problems to our capabilities" |
| `05_demo-storyboard.md` | `/presales:demo:storyboard [product]` |
| `05a_picture-pitch.md` | `/presales:demo:picture-pitch` |
| `06_poc-evaluation-plan.md` | `/presales:deal:poc-plan` |
| `06a_poc-readout.md` | `/presales:deal:poc-readout` |
| `06b_poc-to-prod.md` | `/presales:deal:poc-to-prod` |
| `07_osd-draft.md` | `/presales:handover:osd-draft [account]` |
| `07a_solution-architecture.md` | `/presales:handover:architecture` |
| `08_competitive-read.md` | say "battlecard for [Competitor]" |
| `08a_status-quo-plan.md` | say "they might do nothing" |
| `09_handover-package.md` | `/presales:handover:doc [deal]` |
| `10_close-plan.md` | `/presales:deal:close-plan` |
| `11_nurture-plan.md` | `/presales:handover:nurture` |
| `12_expansion-plan.md` | `/presales:account:expand` |
| `13_value-realized.md` | `/presales:value:realized` |

## Keep it clean

- Do not copy CRM data (stage, close date, value) into these files; read it from the CRM.
- Before anything goes to the customer, say "tag this" to label each claim Confirmed, Inferred or Unknown.
- This folder holds customer information. Keep it out of any Git repository.
