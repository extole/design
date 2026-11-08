# Extole design

The home of Extole's family of design systems: the small **shared core** every channel starts from,
the **member template** every channel system follows, the index of members, and the systems that
have no other home. **Decks** is the first member built here.

## The family

Each channel has its own system, owned by the team that owns the channel and kept next to the work it
styles. The channels are allowed to differ. The shared core is the short list of things that should
not.

| Member | Channel | Lives in | Owner | Status |
| --- | --- | --- | --- | --- |
| Shared core | Logo, the red, ink, fonts, voice, footer text | this repo, [`core/`](core/) | to be named (Phase 0) | draft v0.1 |
| Decks | Client reviews, pitches, internal updates | this repo, [`members/decks/`](members/decks/) | to be named (Phase 0) | draft v0.1 |
| Platform UX/UI | my.extole.com | [`extole/showtime`](https://github.com/extole/showtime) `src/design-system/` | none in CODEOWNERS | live, not yet on the template |
| Marketing | www.extole.com | [`extole/extole-com`](https://github.com/extole/extole-com) | @pdavidsonExtole (CODEOWNERS) | live, not yet on the template |
| Documentation | docs.extole.com | [`extole/product-docs`](https://github.com/extole/product-docs) | @ekthayer for content; theme CSS has none | no visual rules yet |
| Consumer creatives | Offers, emails, microsites, reward banks | [`extole/creative`](https://github.com/extole/creative) | @kwburgess @dixismda (CODEOWNERS) | tokens in open creative#3517 |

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
