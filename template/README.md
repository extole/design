# Member template

Copy this directory to start a channel system. A member that lives in its own repo (showtime,
extole-com, product-docs, creative) copies it there and adds one entry to this repo's
`members.json`; a member with no other home goes under `members/<id>/` here.

| File | Part | What goes in it |
| --- | --- | --- |
| `tokens.json` | Tokens | DTCG values. Reference the core as `{core.<path>}`. Every token carries `$extensions["com.extole.rule"]` |
| `guidance.md` | Guidance | Audience, principles, the building blocks, do's and don'ts, common mistakes |
| `rubric.md` | Guidance | The taste rubric: what a reviewer scores, and the pass mark |
| `SKILL.md` | AI skill | Goes to `.agents/skills/<name>/SKILL.md`. The guidance written as steps an assistant follows |

Building blocks (components, a Slides master, email starters) live wherever the channel's tool keeps
them. `guidance.md` links each one.

## The rule record

```json
"$extensions": {
  "com.extole.rule": {
    "source": "where this was found or decided: a file, a deck, a decision thread",
    "scope": "where it applies",
    "owner": "a GitHub login, or 'unassigned (Phase 0)'",
    "version": "semver; bump it when the value changes",
    "status": "observed | proposed | approved"
  }
}
```

Add `"overrides": "core.<path>"` when the member deliberately differs from the core.

## Done means

A teammate who did not write the member and an AI using only `SKILL.md` each produce one
representative artifact, and both pass `rubric.md` in a blind review.
