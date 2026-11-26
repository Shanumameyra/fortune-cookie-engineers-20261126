# NOTES — Fortune Cookie Funnies for Engineers

- Bounty: Fortune Cookie Funnies for Engineers
- Slug: u-eager-stork-81-9647-fortune-cookie-funnies-for-866bde2a
- Prize: $2 (1st place only)
- Deadline: 21:50 WIB, 26 Nov 2026 (2026-11-26T14:50:00Z)
- opensAt (verified via API): 2026-11-26T05:47:47.000Z
- Fee status: FREE — entryFeeUsd null (verified via API before building)
- submissionCount at build time: 821
- Blind rounds: no live rank/score until results are published; next round 2026-11-26T08:48:31Z.

## Entry

> You will spend a week hunting a bug caused by a missing semicolon in a language with no semicolons.

99 characters, single line. `main.py` writes it deterministically to
`/output/entry.txt` (grader path) or `entry.txt` beside the script locally.
Verified: two runs (repo dir + fresh /tmp dir) produce byte-identical output.

## Baseline / top-1 calibration

Judge is an AI comedy editor doing pairwise picks, weighed in order:
1. a real fortune-cookie message for a software engineer,
2. genuinely funny on first read, real punchline (not a half-working pun),
3. sounds like a fortune cookie, twist from code/deploys/bugs/standups,
4. fresh — not a mug/sticker/conference-slide stock joke,
5. tight — every word earns its place, funniest word at the end.

Calibration: classic fortune-cookie voice ("You will spend a week…"),
engineer-specific twist (hunting a bug), and a surprise reversal as the
punchline sitting on the final word ("semicolons") — a bug caused by a
missing semicolon in a language that has none. Avoided the stock lines
already visible in the field (Friday deploys, "still working on it"
standups, soulmate-in-code-review, merge conflicts). The line is original,
authored for this bounty from the brief.
