# extole/design

The index of Extole's design systems, the shared brand core, the member template, and the members
that have no other home (decks). Read `README.md` for the structure.

## Rules for changing this repo

- **Every token carries its rule record**: `$extensions["com.extole.rule"]` with source, scope,
  owner, version and status. `python3 scripts/check_tokens.py` fails without it; run it before you
  push.
- **Never mark a rule `approved` yourself.** Only the owner named on it does, in a pull request
  they approve. Observed and proposed are yours to write.
- **Bump `version` when a value changes**, and say what it was in the pull request.
- **A member that lives in another repo stays there.** This repo holds its entry in
  `members.json`, never a copy of its tokens.
- **The core stays small.** Add to it only something every channel uses.
- Making a deck: read `.agents/skills/extole-decks/SKILL.md`.
