# Extole design

The home of Extole's family of design systems: the small **shared core** every channel starts from,
the **member template** every channel system follows, the index of members, and the systems that
have no other home. **Decks** is the first member built here.

How it all works as one system, with diagrams and the procedures for using, changing, approving and
adding to it: [`docs/runbooks/design-family.md`](docs/runbooks/design-family.md).

## The family

Each channel has its own system, owned by the team that owns the channel and kept next to the work it
styles. The channels are allowed to differ. The shared core is the short list of things that should
not.

| Member | Channel | People read | Tokens | Rubric | AI skill | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Platform UX/UI | my.extole.com | [Labs Design System](https://my.extole.com/labs/design-system) | [`designTokens.ts`](https://github.com/extole/showtime/blob/master/src/design-system/foundations/designTokens.ts); DTCG files in [showtime#5576](https://github.com/extole/showtime/pull/5576) | `ux/design-rubric.md`, in [showtime#6144](https://github.com/extole/showtime/pull/6144) | [`design-system-lookup`](https://github.com/extole/showtime/blob/master/.agents/skills/design-system-lookup/SKILL.md), [`design-system-authoring`](https://github.com/extole/showtime/blob/master/.agents/skills/design-system-authoring/SKILL.md) | none in CODEOWNERS | live |
| Marketing | www.extole.com | [Site Architecture](https://www.extole.com/site-architecture/) | [`global.css`](https://github.com/extole/extole-com/blob/main/src/styles/global.css) `@theme` | `docs/design-rubric.md`, in [extole-com#81](https://github.com/extole/extole-com/pull/81) | `marketing-site-design`, in [extole-com#81](https://github.com/extole/extole-com/pull/81) | @pdavidsonExtole (CODEOWNERS) | live |
| Documentation | docs.extole.com | [docs.extole.com](https://docs.extole.com) | none yet; hard-coded in [`public/style.css`](https://github.com/extole/product-docs/blob/main/public/style.css) and [`style.css`](https://github.com/extole/product-docs/blob/main/style.css) | in the skill, in [product-docs#445](https://github.com/extole/product-docs/pull/445) | `docs-site-design`, in [product-docs#445](https://github.com/extole/product-docs/pull/445) | @ekthayer for content; the stylesheets have none | live |
| Shared core | Logo, the red, ink, slate, fonts and weights, voice, footer text | [`core/`](core/) | [`core/tokens.json`](core/tokens.json) | none | none | to be named | draft v0.1; next |
| Decks | Client reviews, pitches, internal updates | [`members/decks/`](members/decks/) | [`members/decks/tokens.json`](members/decks/tokens.json) | [`rubric.md`](members/decks/rubric.md) | [`extole-decks`](.agents/skills/extole-decks/SKILL.md) | to be named | draft v0.1; after the core |
| Consumer creatives | Offers, emails, microsites, reward banks | not yet | in open [creative#3517](https://github.com/extole/creative/pull/3517) | none | in creative#3517 | @kwburgess @dixismda (CODEOWNERS) | in flight |

The order is the plan: the three live members first, then the core they share, then decks.
[`members.json`](members.json) is the same list in a form tools read.

## Every member has the same four parts

So a person or an AI knows where to look in any of them. [`template/`](template/) is the starting
point for a new member.

1. **Tokens.** Color, type, spacing and layout values in [DTCG](https://www.designtokens.org/) JSON.
   Every value an author is meant to use carries `$extensions["com.extole.rule"]`: its source, scope,
   owner, version and status.
2. **Building blocks.** What people actually edit: components, page blocks, a Slides master, email
   starters.
3. **Guidance.** Audience and tasks, principles, do's and don'ts, common mistakes, and the **taste
   rubric** for that channel.
4. **An AI skill.** The same guidance written so an assistant can follow it, in
   `.agents/skills/<name>/SKILL.md`.

A member may override the core. It says so in its own tokens with a `$extensions["com.extole.rule"].overrides`
entry naming the core token, so the difference is on purpose and visible.

## Status of a rule

Each rule says which of these it is, so nobody reads a proposal as an approved rule:

- `observed`: found in existing work. Nobody approved it.
- `proposed`: written here as a suggestion, waiting for the owner.
- `approved`: the owner said yes. `version` moves when it changes.

## How people and AI reach it

- **People** read each member's guidance page. The live catalogs (my.extole's Labs Design System,
  extole.com/site-architecture) stay where they are; this README is the index that links them.
- **Engineers' AI tools** (Claude Code, Cursor) load this repo's skills through tech's skill sync,
  like any other repo.
- **Everyone else's AI** reaches the skills through the Extole assistant's catalog, per the
  [Design - Skills Repository](https://extole.atlassian.net/wiki/spaces/PROD/pages/4848943134/Design+-+Skills+Repository)
  plan.
- **Figma, Lovable and Claude Design** get downloadable packages built from the tokens, as my.extole
  already does.

## Checking it

```bash
python3 scripts/check_tokens.py
```

Fails on a token with no source, scope, owner, version or status, on a reference to a token that
does not exist, and on a text and background pair a member declares that is below its stated
contrast minimum. CI runs the same command as the `check` job.
