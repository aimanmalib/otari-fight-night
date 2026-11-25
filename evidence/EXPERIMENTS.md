# Experiments

Every fight run for this entry, in the order it was run. Cards and request logs are in [cards/](cards/), named
`<label>.md`, `<label>.json` and `<label>.log.jsonl` (the kit's `.gitignore` ignores the original file names).
Net repair is the referee's number from the card; delta = team minus stock on the same file and machine.

The pre-registration for the entry's own team (tuning seeds, held-out seeds, the rule for accepting a change and the rule for picking
the final team) is added to this file and committed before that team's first fight.

## Runs

| UTC | Label | Team file (sha256) | Seed | Rows | Net repair team / stock | Delta | Broken team / stock | Dup / junk kept | Dropped | Failed | Seconds team / stock | GB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-25 18:21 | kit-default-12345-rows20 | `team.yml` = kit default `small-batches` (`ae6f6df082b8`) | 12345 | 20 | 50.0 % / 50.0 % | +0.0 | 4 / 3 | 0 / 0 | 0 | 0 | 28.0 / 28.4 | 1.93 |

Notes on the runs:

- `kit-default-12345-rows20`: smoke run before any team change, to check the laptop and to capture the terminal screenshot in the
  README. Referee commit `c90c3df`, referee sha256 `f8ffb651e804`, stock `13571dac3037`. Largest team request: 1,598 tokens (stock: 2,142).
  `fight.py check-card` in a fresh clone of the kit: the referee-commit check passed; the card fails only because it has 20 rows
  instead of the scored 50. Not a candidate.
