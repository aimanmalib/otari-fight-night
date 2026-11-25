# Experiments

Every fight run for this entry, in the order it was run. Cards and request logs are in [cards/](cards/), named
`<label>.md`, `<label>.json` and `<label>.log.jsonl` (the kit's `.gitignore` ignores the original file names).
Net repair is the referee's number from the card; delta = team minus stock on the same file and machine.

## Pre-registration

Written and committed before the first fight of the entry's own team. Nothing below is changed after a held-out seed has been run;
any later change is added as a dated line under Deviations, never edited in place.

**Seeds.** Drawn on 2026-11-25 with `random.Random(20261125)`, excluding 699495 and 20261120.

| Set | Seeds | Used for |
|---|---|---|
| Tuning | 886617, 961767, 10972, 331356, 475653 | every change to a prompt, model or batch size |
| Stress | 16771, 1491, 4419, 8063, 18698 | worst cases of the public generator: many junk rows (16771), many duplicates (1491), swapped rows (4419), many problems (8063), many rows (18698) |
| Held-out | 588998, 257837, 988644, 39782, 547456 | only once the team is chosen for the final comparison; no tuning after a held-out run |

Any other seed that gets run is listed in the Runs table with its reason. No run is left out of the table.

**Accepting a change (tuning).** One change at a time, measured on the five tuning seeds, one run each. A change is kept if the mean
net repair rises by at least 1.0 point and the mean number of broken clean cells does not rise by more than 0.5; or if the mean net
repair stays within 0.5 points and seconds drop by at least 10 % or the model weights (GB) drop. If the two means are less than 2.0 points
apart, both variants are run once more on the same five seeds and the mean of ten runs decides. A change to one column is first measured
on that column alone, outside the fight, and only goes to a full fight if it fixes at least as many cells as before and breaks none.

**Choosing the submitted team.** Candidates are compared on mean delta (team minus stock) over the five held-out seeds. Higher mean
delta wins; if two candidates are within 1.0 point, the one with fewer GB of model weights wins, then the faster one. A candidate that
keeps a junk row or a duplicate, drops a real row, or has a failed request on any held-out seed loses to the other candidate, and the
reason is written here.

**Requests.** Every request stays within `prompt_tokens + completion_tokens <= 3,300` and every batch has at most 20 rows, because the
Ollama context on the test machine is 4,096 tokens. Amounts are returned as quoted strings with two decimals. Every request log in
[cards/](cards/) is checked against this limit.

**The card that leads SUBMISSION.md.** The headline card is the run of the final `team.yml` with the highest delta among all recorded
runs of that team (held-out seeds and any later run of the final file). The first sentence next to it gives the mean and the lowest
delta over every seed the final team ran, and the full table of seeds is printed below it.

**Deviations from the original plan** (each measured; date = when it was decided):

- 2026-11-25: the kit history is joined with a merge commit that has upstream `main` as its first parent, instead of rebasing onto it and
  force-pushing. Same tree, same referee commit `c90c3df`, no rewritten history.
- 2026-11-25: no `dedupe` stage over the whole file in one request. Measured on 2026-11-25: 50+ rows in one request exceed the
  4,096-token context and the reply is cut off; with 30-row batches the copies of a duplicate fall into different batches and most
  stay. Duplicates are removed instead by two `sweep` stages that mark every row `drop`; the referee keeps one copy of each id and
  refuses to delete the rest (shown on the card as "Real rows a model tried to delete (refused)").
- 2026-11-25: the model limit of 1.5b parameters per stage is dropped. Measured on 2026-11-25: the 1.5b model fixed less than half of the
  dirty dates and categories in a column test; `qwen2.5:3b` (the stock team's model) does those two columns.
- 2026-11-25: the context limit is 4,096 tokens (Ollama default, read from `ollama ps`), not the model's full context. Batch sizes are
  chosen to stay under 3,300 tokens per request.

## Runs

| UTC | Label | Team file (sha256) | Seed | Rows | Net repair team / stock | Delta | Broken team / stock | Dup / junk kept | Dropped | Failed | Seconds team / stock | GB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-25 18:21 | kit-default-12345-rows20 | `team.yml` = kit default `small-batches` (`ae6f6df082b8`) | 12345 | 20 | 50.0 % / 50.0 % | +0.0 | 4 / 3 | 0 / 0 | 0 | 0 | 28.0 / 28.4 | 1.93 |
| 2026-11-25 19:20 | column-locks-886617 | `team.yml` = `teams/column-locks.yml` with root-relative prompt paths (`aea5f3c254cc`) | 886617 | 50 | 87.4 % / 64.4 % | +23.0 | 2 / 8 | 0 / 0 | 0 | 0 | 82.9 / 76.8 | 2.92 |
| 2026-11-25 19:23 | column-locks-16771 | `team.yml` = `teams/column-locks.yml` with root-relative prompt paths (`aea5f3c254cc`) | 16771 | 50 | 89.9 % / 53.9 % | +36.0 | 2 / 10 | 0 / 0 | 0 | 0 | 94.3 / 77.8 | 2.92 |
| 2026-11-25 19:26 | column-locks-1491 | `team.yml` = `teams/column-locks.yml` with root-relative prompt paths (`aea5f3c254cc`) | 1491 | 50 | 81.7 % / 57.0 % | +24.7 | 4 / 1 | 0 / 0 | 0 | 0 | 87.7 / 87.9 | 2.92 |

Notes on the runs:

- `kit-default-12345-rows20`: smoke run before any team change, to check the laptop and to capture the terminal screenshot in the
  README. Referee commit `c90c3df`, referee sha256 `f8ffb651e804`, stock `13571dac3037`. Largest team request: 1,598 tokens (stock: 2,142).
  `fight.py check-card` in a fresh clone of the kit: the referee-commit check passed; the card fails only because it has 20 rows
  instead of the scored 50. Not a candidate.
- `column-locks-886617`, `column-locks-16771`, `column-locks-1491`: first fights of the entry's own team, to check that junk rows
  and duplicate copies are removed on a tuning seed (886617) and two stress seeds (16771: 10 junk rows; 1491: the most duplicate
  copies). In all three: duplicates kept 0, junk rows kept 0, real rows dropped 0, failed requests 0, answer-key check clean,
  requests served locally 100 %. Largest request (prompt + completion tokens): 2,338, 2,354 and 2,332, all in the `date` stage;
  largest batch 20 rows. "Real rows a model tried to delete (refused)": 68, 93 and 81 for the team (stock: 49, 44, 36), because the two
  `sweep` stages mark every row on purpose. Before these fights the team was dry-run with a perfect fake model through the real
  referee code (`evidence/dry_run.py`, 50 seeds: 344 duplicate copies and 122 junk rows, all removed, no real row dropped) and the
  referee's answer-key scan found nothing in the prompts on 1,500 generated files.
- Column lab, 2026-11-25 (no fight, no card): 56 single-column runs on the five tuning seeds, straight to Ollama on the same laptop,
  recorded in [LAB.md](LAB.md) and [lab/results.jsonl](lab/results.jsonl). Over the five seeds the best configuration per column nets
  445 of 457 dirty cells (fixed minus broken), against 385 for the stages in the three fights above. No held-out seed was used. The next team version
  is built from it and measured here with full fights.
