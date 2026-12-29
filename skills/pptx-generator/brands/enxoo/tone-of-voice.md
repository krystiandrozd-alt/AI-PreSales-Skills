# Enxoo tone of voice (decks)

> Taken from the Enxoo Design System v2 (`voice.md` and the slide guide, snapshot 15 October 2026).
> Colours, fonts and logos live in `${CLAUDE_PLUGIN_ROOT}/skills/brand/brands/enxoo/brand.json`.

## Brand personality

We sound like the senior consultant you trust most: someone who has done this many times, tells you what they found, what to do and what it will take, and stops talking when the point is made.

| We are | Not |
| --- | --- |
| Clear | clever |
| Specific | vague |
| Confident | boastful |
| Helpful | salesy |

Serious more than funny, between formal and casual, respectful, matter-of-fact more than enthusiastic.

## Writing rules

- Sentence case for every slide title, heading, label and button. Capitals only for the first word and names.
- Each content slide makes one point, and its heading states that point as a full sentence of at most 12 words: "Approvals cost the most days", not "Approvals".
- Read only the headings in order: they must tell the whole story, with the answer in the first three slides.
- At most 60 visible words per slide. At most 3 bullets per column, one line each, no full stops.
- Every claim gets a number, a name, a date or an example. If you do not have one, write a bracketed placeholder such as `[€__]` or `[operator]` and list it after the deck.
- British English, numerals with units ("2 days", "12%"), active voice, "we" for Enxoo and "you" for the reader.
- Never: em dashes, exclamation marks, emoji, ALL CAPS, bold for emphasis, "not X, it's Y", reflexive lists of three, questions you answer yourself, "Imagine…", "In conclusion".

## Vocabulary

| Use | Avoid |
| --- | --- |
| quote, order, bill, invoice, configure, deliver, go-live | solution (say what it is), end-to-end (say from what to what) |
| operator, customer, team, week, day | journey (unless a customer journey), ecosystem (unless the Salesforce ecosystem) |
| plan, risk, cost, result | seamless, robust, leverage, empower, unlock, transform, innovative, cutting-edge |
| verbs a person does: "we built", "you approve" | pivotal, crucial, synergy, holistic, best-in-class, world-class |

## Slide design notes

- Light slides: background `#FFFFFF`, text `#000080`, muted text `#5E5EC9`, cards `#F5F5FF`, accent `#0000FF`, lines `#8989BD`.
- Dark slides: background `#0A0A20`, text `#E8E8FF`, muted `#8F8FD8`, cards `#141437` with a 1 px `#6969A7` border, accent `#00D4FF`.
- Alternate light and dark. Section dividers are dark and the slide after one is light.
- Fonts: Gabarito for headings, figures and card titles; Inter Tight for everything else; Instrument Serif Italic only for one accent phrase of 1 to 3 words at the start or end of a display heading, used rarely.
- One weight, 400. No bold and no italic outside the accent phrase.
- Logo top left: `enxoo-horizontal-color` on light slides, `enxoo-horizontal-mono-light` on every dark slide. Resolve with `bh.logo_path(brand, on_dark)`; never redraw or recolour it.
- Coral (`#D20000`) means a problem and nothing else; mint (`#00774F`) means good. Status is always a word plus an icon, never colour alone.
- Icons are Lucide line icons. Never emoji or typed symbols such as ★ ✓ →.

## Content tone for presales decks

- Title slide: the outcome for the customer as the title, one subtitle line.
- Problem slides: the customer's own words and numbers from discovery.
- Solution slides: pain, then what we configure, then the result, one idea per slide.
- Proof slides: real numbers with their source. Quotes are the client's approved words only.
- Closing slide: the ask as the heading and up to 3 next steps with owner and date. Never "Thank you" or "Questions?".

## Deck design discipline

- Canvas 13.333 × 7.5 in. Nothing touches the logo or the footer.
- Nothing smaller than 12 pt on a slide; body around 14 pt, headings around 32 pt, big figures around 64 pt.
- No decorative bars, stock photos or invented logos. Pictures and client logos are files the user supplied.
- Speaker notes carry the talk; the slide carries only what people must see.
