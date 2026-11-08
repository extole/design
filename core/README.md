# Shared core

The few things every channel starts from. Kept small on purpose: anything a channel has a real
reason to do differently belongs in that channel's member, not here.

| Token | Value | Status | Why it is here |
| --- | --- | --- | --- |
| `color.brand.red` | `#e00049` | proposed | Already the logo mark's and my.extole's brand red; passes AA as text (4.92:1). Phase 0 picks the one red |
| `color.brand.red-text` | `#d60042` | proposed | extole.com's accent; 5.33:1 for small text and links |
| `color.ink` | `#383848` | observed | extole.com's text color, and the Brightspeed deck's |
| `color.paper`, `paper-warm`, `cream` | `#ffffff`, `#faf9f7`, `#f3f2f0` | observed | The three backgrounds in use |
| `font.body`, `font.display` | Poppins, Montserrat | observed | extole.com's fonts; Poppins is also the Brightspeed deck's |
| `text.footer-confidential` | "© Extole Inc., All Rights Reserved. PROPRIETARY / CONFIDENTIAL" | observed | The pitch template and the 2026-10 departmental update |
| `contrast.minimum-text`, `minimum-large` | 4.5, 3.0 | proposed | WCAG 2.2 AA |

Not here yet: the logo files (no repo holds the masters; they are in Drive, which was not reviewed)
and the voice, which lives in each channel's own writing guidance today.

Owner: unassigned (Phase 0). Every token's own record is in `tokens.json`.
