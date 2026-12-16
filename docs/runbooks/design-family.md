# Running the design family

How Extole's design systems work as one system, and what to do to use one, change one, approve a
rule or add a member. Read [`README.md`](../../README.md) for the member index; this is how the
parts fit together.

The goal it serves: a teammate and an AI assistant can each use a member's documented system to
make a representative artifact that passes that channel's agreed design and taste criteria.

## The shape

![One small shared core, and one system per channel, owned by its team](diagrams/family.png)

- **The shared core** is the short list every channel starts from: the red, ink, slate and
  sky, backgrounds, fonts and two weights, the confidential footer and the contrast floor. It lives
  in [`core/`](../../core/) and stays small on purpose. The logo files and the voice are not in it yet.
- **A member** is one channel's system, owned by the team that owns the channel. It lives next to
  the work it styles: my.extole in `extole/showtime`, www.extole.com in `extole/extole-com`,
  docs.extole.com in `extole/product-docs`, consumer creatives in `extole/creative`. Decks have no
  other home, so they live here under [`members/decks/`](../../members/decks/).
- **Every member has the same four parts**, so a person or an AI knows where to look in any of
  them: tokens, building blocks, guidance with a taste rubric, and an AI skill.
- **The index** is this repo: `README.md` for people and [`members.json`](../../members.json) for
  tools. It holds one entry per member, pointing at that member's own files. It never copies a
  member's tokens, so there is nothing here to drift.
- **Channels may differ.** A member may override a core token, but it says so on the token, so the
  difference is on purpose and visible.

## How people and AI reach it

![One source, four doors](diagrams/access.png)

Every door reads the same files in the member's repo. Nobody keeps a second copy.

| Who | Door | Status |
| --- | --- | --- |
| Teammates | The live reference pages: [Labs Design System](https://my.extole.com/labs/design-system), [Site Architecture](https://www.extole.com/site-architecture/), [docs.extole.com](https://docs.extole.com). This repo's README links each one | Live |
| Figma, Lovable, Claude Design | **Export** on the Labs Design System page downloads a zip for each tool, built from `designTokens.ts` ([showtime#6121](https://github.com/extole/showtime/pull/6121)) | my.extole only |
| Engineers' AI: Claude Code, Cursor, Ada | `bin/e-fetch` in `extole/tech` clones each repo into `code/`, and `bin/e-agent-skills-sync` links its `.agents/skills/` into the tech session as `zz--<repo>--<skill>` | Live. This repo joins after [tech#2483](https://github.com/extole/tech/pull/2483) |
| Everyone else's AI: the Extole assistant in chat, Slack and MCP | Skills loaded from the assistant's catalog, per the [Design - Skills Repository](https://extole.atlassian.net/wiki/spaces/PROD/pages/4848943134/Design+-+Skills+Repository) plan | Planned, not built |

## How a rule earns its status

![Anyone can observe or propose a rule. Only its owner approves it.](diagrams/rule-lifecycle.png)

Every token an author is meant to use carries a rule record in
`$extensions["com.extole.rule"]`: its `source`, `scope`, `owner`, `version` and `status`, plus
`overrides` when it differs from the core on purpose. The status is one of three:

- `observed`: found in existing work. Nobody approved it.
- `proposed`: written as a suggestion, waiting for the owner.
- `approved`: the owner named on the rule said yes, in a pull request they approved.

Anyone, a person or an agent, may write `observed` and `proposed`. Only the owner moves a rule to
`approved`. When a value changes, its `version` goes up and the pull request says what the old
value was.

`python3 scripts/check_tokens.py` checks the core and every member under `members/`. It fails on a
token with a missing record field, a status that is not one of the three, a `{reference}` to a
token that does not exist, and a declared text pair below its contrast floor (4.5:1 for text,
3.0:1 for large text). The `check` workflow runs it on every pull request. Members that live in
other repos keep their own checks there; showtime's token test is one.

## How we know a member works

![A teammate and an AI each make one artifact. Both must pass, blind.](diagrams/taste-test.png)

A member is working when a teammate who did not write it, and an AI using only its skill, each make
one representative artifact, and both pass the member's rubric in a blind review. Each rubric scores
eight criteria 0, 1 or 2. The proposed pass mark on all four rubrics today is 12 of 16, with no
criterion at 0; each owner sets the real one.

When an artifact fails, fix the system rather than the artifact: the guidance, the skill, the
building blocks or the rubric. Then run the test again.

## Procedures

### Make an artifact

1. Find the member for your channel in the [README](../../README.md) table.
2. A person reads its guidance and works from its building blocks. An AI reads its skill; in
   Claude Code or Cursor that loads on its own when the repo is checked out.
3. Use only the member's tokens. A value that is not a token is a rule nobody has agreed yet, so
   propose it instead of using it.
4. Score the result against the member's rubric before you hand it over, and say the score and the
   weakest criterion. Say which rules it used are not approved yet.

### Run the taste test on a member

1. Pick one artifact the channel makes often: a screen, a page, a deck.
2. Give the same brief to a teammate who did not write the member, and to an AI with only the
   member's skill.
3. Have a third person score both against the rubric without knowing who made which.
4. Both pass: record the result on the member's ticket. Either fails: change the guidance, skill,
   building blocks or rubric that let it fail, and run it again.

### Change a token or a rule

1. Edit the token in the member's own repo. For the core and decks, that is this repo.
2. Bump `version`, and keep `status` honest: a changed value you have not had approved is
   `proposed`.
3. Run `python3 scripts/check_tokens.py` here, or the member's own check in its repo.
4. Open a pull request that says the old value and the new one, and request the owner named on the
   rule.

### Approve a rule

Only the owner named on the rule does this. Change its `status` to `approved` in a pull request,
and approve that pull request. Nobody approves a rule on someone else's behalf, and an agent never
does.

### Override the core in a member

Add the member's own token and put `"overrides": "core.<path>"` in its rule record, with the reason
in `source`. The check does not stop an override; the record is what makes it visible.

### Add a member

1. Copy [`template/`](../../template/). A member with its own repo copies it there; a member with no
   other home goes under `members/<id>/` here.
2. Fill in the four parts. Write each rule as `observed` or `proposed`, never `approved`.
3. Put the skill at `.agents/skills/<name>/SKILL.md` in that repo, so engineers' AI tools load it.
4. Add one entry to [`members.json`](../../members.json) and one row to the README table here.
   Name the owner, or write `to be named` until there is one.
5. Run the taste test before you call it live.

## Where it stands, 2026-11-09

Six draft pull requests on ENG-36774 bring the three live members onto the template. Merge them in
this order, because the index here points at paths the first three add:

1. [showtime#6144](https://github.com/extole/showtime/pull/6144): the my.extole rubric.
2. [extole-com#81](https://github.com/extole/extole-com/pull/81): the marketing skill and rubric.
3. [product-docs#445](https://github.com/extole/product-docs/pull/445): the docs skill and rubric.
4. [design#1](https://github.com/extole/design/pull/1): the index pointed at all three, and this
   runbook.
5. [tech#2483](https://github.com/extole/tech/pull/2483): registers this repo, so agents get it
   checked out.
6. [ada#1282](https://github.com/extole/ada/pull/1282): lets Ada work in this repo. Merge it after
   tech#2483.

Next, in the order the project set: name an owner for the core and settle its one red, then build
the decks member out, starting with a Slides master.

Still open: no member has an approved rule yet; showtime's per-token rule record is waiting on the
DTCG files in [showtime#5576](https://github.com/extole/showtime/pull/5576); creatives' tokens are
in [creative#3517](https://github.com/extole/creative/pull/3517); and the Extole assistant cannot
reach any member's skill yet.

## The diagrams

Each diagram is an SVG in [`diagrams/`](diagrams/), drawn in the decks member's own tokens, with a
PNG rendered from it for the page. Edit the SVG, then render the PNG with Poppins installed:

```bash
rsvg-convert -z 1.5 docs/runbooks/diagrams/family.svg -o docs/runbooks/diagrams/family.png
```
