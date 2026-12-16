# Shared core

The few things every channel starts from. Kept small on purpose: anything a channel has a real
reason to do differently belongs in that channel's member, not here.

| Token | Value | Status | Why it is here |
| --- | --- | --- | --- |
| `color.brand.red` | `#e00049` | proposed | Already the logo mark's and my.extole's brand red; passes AA as text (4.92:1). Phase 0 picks the one red |
| `color.brand.red-text` | `#d60042` | proposed | extole.com's accent; 5.33:1 for small text and links |
| `color.ink` | `#383848` | observed | extole.com's text color, and the Brightspeed deck's |
| `color.paper`, `paper-warm`, `cream` | `#ffffff`, `#faf9f7`, `#f3f2f0` | observed | The three backgrounds in use |
| `color.slate` | `#3c4260` | proposed | The one dark blue, extole.com's. my.extole (`#202c3d`) and docs (`#0b123d`) may override it, on the record in their own repos |
| `color.sky` | `#c0d4e6` | proposed | Light blue fill beside slate. Only extole.com uses it today: an exception to "the core stays small", made on purpose |
| `font.body`, `font.display` | Poppins, Montserrat | observed | extole.com's fonts; Poppins is also the Brightspeed deck's |
| `fontWeight.regular` | 400 | observed | Running copy in extole.com, my.extole, docs and the Brightspeed deck |
| `fontWeight.semibold` | 600 | proposed | Eyebrows, labels, buttons and small titles in extole.com, my.extole and docs; decks propose it for the kicker |
| `text.footer-confidential` | "© Extole Inc., All Rights Reserved. PROPRIETARY / CONFIDENTIAL" | observed | The pitch template and the 2026-10 departmental update |
| `contrast.minimum-text`, `minimum-large` | 4.5, 3.0 | proposed | WCAG 2.2 AA |

The slate, sky and semibold decisions were made by Paul Davidson on 2026-12-16 and are on each
token's record as `decision`. They stay `proposed` until the core's owner approves them.

## Rules

Every channel keeps these. They need no token.

| Rule | Status | Why |
| --- | --- | --- |
| On a dark ground, red turns white: never a light pink or blush | proposed | Both reds fail on every dark ground in use: on ink 2.33:1 and 2.15:1, on slate 1.99:1 and 1.84:1. extole.com's base styles and the deck title slides already do this |
| One title per page or slide | proposed | extole.com's single `h1`, my.extole's page title, a deck slide's headline |
| An eyebrow is a short label in capitals, on one line, above its title, tracked open. Its size, weight, color and tracking stay the channel's | proposed | Every channel has one, set differently: extole.com Semibold 0.06em, my.extole Regular 0.05em, docs Bold 0.12em, decks Semibold 0.06em |
| Never hard-code a color, font or size that a token covers | proposed | extole.com and my.extole already make this rule for their own tokens |

## Contrast pairs

Measured with WCAG 2.2, beyond the ones each member declares.

| Text | On | Ratio |
| --- | --- | --- |
| `color.brand.red-text` | `color.ink` | 2.15, fails both floors |
| white | `color.slate` | 9.81 |
| `color.brand.red` / `red-text` | `color.slate` | 1.99 / 1.84, fails both floors |
| `color.ink` / `color.slate` | `color.sky` | 7.55 / 6.45 |
| `color.brand.red-text` / `red` | `color.sky` | 3.50 / 3.24, large text only |
| `color.sky` as text | `color.paper` | 1.52: a fill, not a text color |

Not here yet: the logo files (no repo holds the masters; they are in Drive, which was not reviewed)
and the voice, which lives in each channel's own writing guidance today.

Not here on purpose: extole.com's callout yellow (`#fff7c0`) and its type scale (Montserrat Light
titles, Georgia italic accents, ExtraBold stat numbers). No other channel uses them, so they stay in
extole-com's `src/styles/global.css`.

Owner: unassigned (Phase 0). Every token's own record is in `tokens.json`.
