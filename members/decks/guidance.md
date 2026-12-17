# Decks guidance

Owner: unassigned (Phase 0). Version: 0.2.0.

The direction here is the **Brightspeed × Extole 2026 YTD Referral Review** (Google Slides, 17
slides, 16:9). It is the strongest candidate for an approved direction, and it is not approved yet:
every rule below is *observed* in that deck or *proposed* from it, as `tokens.json` records.
Two later sources are proposed only: the type weights come from a second client review deck
(December 2026), and the four QBR layouts and their charts from an Extole QBR deck.

## Audience and tasks

- **Clients**: QBRs and year-to-date reviews. They want to know what happened, why, and what to do
  next, and they forward the deck to people who were not in the meeting.
- **Prospects**: pitch decks. They want proof and a picture of their own program.
- **Extole leadership**: board and departmental updates.

The first building block is for client reviews, because that is the deck made most often and the
one with the most at stake.

## Principles

1. **The headline states the finding.** "Traffic dropped without the CTAs. The $150 offer made up for
   it." Not "Impact of removing the CTAs". The topic goes in the kicker above it.
2. **Every number says where it came from.** A data slide carries a source line with the system and
   the date range.
3. **One accent per slide.** Red marks the one thing the slide is about: the kicker, the key number,
   or one series. Everything else is ink and grays.
4. **Numbers come with a comparison.** A KPI card says against what: last period, the target, the
   peer group.
5. **A slide ends with what to do**, when there is something to do.

*(Open, for the owner)* Does the red kicker count as the one red thing? The layout components
drafted for the Slides master read principle 3 as the red kicker plus at most one red element in
the evidence: a key number, a key card or the series the slide is about.

## Building blocks

The Slides master is the main building block and does not exist yet; it is pilot deliverable 2.
These are its layouts. The first ten are seen in the Brightspeed deck; the four marked QBR, in an
Extole QBR deck:

| Layout | Use it for | Seen on |
| --- | --- | --- |
| Title (dark) | Deck title, client × Extole, presenter, month | slide 1 |
| Agenda | Up to four numbered sections, one line each | slide 2 |
| Section divider (dark) | Section number, name, and the section's finding in one sentence | "01 Refer a Neighbor" |
| KPI grid | 3 to 7 numbers, each with a one-line label, and a note line under the grid | "Refer a Neighbor: 2026 results" |
| Chart with callouts | One chart on the left, two or three numbers on the right that explain it | "Impact of removing the CTAs" |
| Scenarios | Today against two or three forecasts, side by side, with the assumption under each | "Forecast: adding the CTAs back" |
| Ranked table with tips | A short ranked list on the left, two to four recommendation cards on the right | "Top advocates" |
| Comparison table | Rows of peers, the client's own row last | "How Brightspeed's offer compares" |
| Card grid | Three to six short labelled ideas: channels, offers, stages | "Where top programs promote", "Loyalty and offer management" |
| Close | "Thank you" and questions | last slide |
| Metric tiles *(proposed)* | Two to six metrics, each against its target, beside two or three sentences of commentary | QBR: key metrics |
| Matrix table *(proposed)* | Rows against columns of short phrases, such as each program's advocate and friend reward; the client's own row in bold | QBR: reward matrix |
| Scorecard *(proposed)* | Two to six graded areas, each with the metric behind its grade | QBR: scorecard |
| Content *(proposed)* | The kicker, headline and footer around one or two charts | QBR: metric cards, top CTAs |

*(proposed)* Put next steps, each with an owner, on the slide before the close. The Brightspeed
deck carries its one "Recommended next step" inside the top-employees slide instead.

Every slide except the title has the footer: `{client} × Extole · {deck title}` on the left, and on
the right the source line on a data slide or "Extole confidential" on any other.

## Type, color, spacing

- *(proposed)* Poppins for text, charts included; Montserrat Light for headlines and key numbers.
  Semibold for the kicker and column heads, Medium for card titles, Bold only for a key value in a
  table or list.
- Kicker in capitals, small, red. Headline under it, ink, sentence case.
- *(proposed)* On title and divider slides the kicker is white (`text-on-dark`), not red: red on
  ink is 2.33:1.
- Light slides on warm off-white; title and divider slides on ink with white text.
- Sizes, weights, line heights, tracking, spacing and the card corner are in `tokens.json`, as
  Slides points at the default 16:9 page.

## Data visualization

- Charts are built in Slides or rendered by script from data, never pasted as a picture of another
  tool's chart. A pasted chart brings its own font and colors.
- The series the slide is about is red; a comparison is ink; context is gray. No more than four
  series.
- Legends use the client's words: "Refer a Neighbor", not `raf-landing-page`.
- Label the axis in the deck font, and start a bar chart's axis at zero.
- *(proposed)* **Target card**: one metric against its target, on an offset edge in the status
  color.
- *(proposed)* **Share bars**: a ranked share of a total, such as shares by CTA. Bars to scale in
  ink, the one bar the slide is about in red; never a ramp of shades.

### Status

*(proposed)* A metric on or ahead of its target is marked `color.good`; behind it, `color.bad`;
with no target, nothing. A status always shows its target, so color is never the only signal.
Status marks are shapes: a tile's fill, a card's edge, a grade panel. They are never text, and they
do not count as the slide's one red thing.

## Imagery

- Only the client's own screens, or invented ones. Never another client's screen or logo in a
  deck made for somebody else.
- Phone and browser mockups are framed, not floating screenshots.

## Accessibility

Every text and background pair in `tokens.json` is measured by `scripts/check_tokens.py`. Body text
needs 4.5:1, large numbers and kickers 3:1. Do not put red body text on the warm background.
`color.good` is 3.78:1 on it, enough for a status mark and not for text; never put red text on
`color.bad-fill` (4.30:1).

## Do and don't

| Do | Don't |
| --- | --- |
| "The $150 offer grew shares 46%" | "Shares overview" |
| Source: Extole reporting, Jan 1 – Nov 5, 2026 | A number with no source |
| One red thing per slide | Red headline, red chart and red callout on one slide |
| Client names in the client's words | System event names in legends |
| Show a range when the forecast is uncertain ("≈ 1,200–3,350") | A single forecast number with no assumption |

## Common mistakes

Seen in real decks, listed in the 2026-11-08 assessment:

- Charts pasted as images with serif labels (Brightspeed deck).
- Raw event names such as `account_menu` as chart legends (Subscription Growth pitch template).
- Other clients' screenshots inside a reusable template (Subscription Growth pitch template).
- Copying "the docs look": the docs site's Space Mono headings belong to the docs homepage and are
  not in the decks tokens.
