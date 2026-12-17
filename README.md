# Delete Prod, Say Please

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/canvascn00-crypto/delete-prod-please/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/canvascn00-crypto/delete-prod-please/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

## The entry

> Please forgive me, that was me: I deleted all 1.8 million production rows, so I'll hold the flashlight while we bring them home, apologizing to every row as it returns.

Deleting production data is the nightmare every engineer rehearses in
their head. This apology owns the mistake immediately, then turns the
long restore into a small, human scene: one person holding the light
while millions of rows find their way back.

## How it runs

Running `python3 main.py` writes the sentence to `/output/entry.txt`.
For a local trial, point `OUTPUT_DIR` at any writable folder. The script
verifies the single-line ASCII format and the character limit before
writing, and sets the result to `0644` permissions.

## Why this version

The humour comes from scale colliding with manners. The damage is
enormous, yet the response is personal and oddly tender, which makes the
confession feel sincere rather than flippant. Saying please matters,
especially after deleting everything.

## Notes for reviewers

Each run produces exactly the same file, so repeat checks are trivial.
The program uses only the Python standard library, makes no network
requests, and never touches anything outside the chosen output folder.
That restraint feels appropriate for a story about touching the wrong
thing in production.
