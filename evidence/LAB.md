# Column lab

A full fight takes about two and a half minutes per seed and mixes every stage together, so a prompt change in one
column is hard to see in it. The lab runs **one column stage on its own**, straight to Ollama on the same laptop that
runs the fights, and scores every cell of that column. One configuration over five seeds takes 15 to 170 seconds.
Only configurations that win here go on to full fights (see `EXPERIMENTS.md`).

## How the lab works

- Script: [`lab/lab.py`](lab/lab.py), run from the root of a kit checkout. It imports the referee's own row
  generator, `parse_rows`, `_merge`, `_public` and `MAX_TOKENS_PER_ROW`, and sends the same user message, the same
  `max_tokens` and the same temperature (0.1) as a single-model `vote` stage. Only the gateway is skipped.
- Rows: `ROWS=50`, preset `medium`, first copy of every id, junk rows removed. That is the state the column stages see
  after the junk and duplicate passes, which the fights already show at 0 junk and 0 duplicates kept.
- Score per configuration: **fixed** (dirty cells made right), **broken** (clean cells made wrong), **lost** (rows the
  model did not answer, kept as they were), **net** = fixed minus broken, request seconds, and the largest
  `total_tokens` of any single request.
- Route simulation (`--route lab/vendors.txt`): a row whose value, with spaces trimmed, is one of the 31 vendor names
  skips the fixer, as a `route` stage does. `--keep` sends those rows to a second prompt instead of skipping them.
- Category runs 14 to 17, 35, 49 and 55 set the vendor to its right value first, because in the team the vendor stage
  runs before the category stage. Runs 5 and 39 did not.
- Seeds: only the tuning seeds from the pre-registration (886617, 961767, 10972, 331356, 475653). Early runs used the
  first three; every configuration that was kept was confirmed on all five. No held-out seed was used.
- Every run is in [`lab/results.jsonl`](lab/results.jsonl), including the ones that lost. Prompts: the team's prompts
  are in `prompts/column-locks/`; prompts written only for the lab are in `prompts/lab/`. The sha in the tables is the
  first 12 hex characters of the prompt file's sha256.

Rerun one line, for example the vendor result below, from the repository root:

```
uv run python evidence/lab/lab.py qwen2.5:3b vendor prompts/column-locks/vendor.md 1 \
  886617,961767,10972,331356,475653 --route evidence/lab/vendors.txt \
  --keep qwen2.5:1.5b:prompts/lab/vendor-keep2.md:20
```

Expect a cell or two of difference between reruns: temperature 0.1 is not zero, and the same configuration moved by
one cell when it was repeated (runs 23 and 28 for amount: net 54, then 53).

## Result: current team against the best lab configuration (five seeds, 250 rows)

| Column | Current team | Net | Best lab configuration | Net | Change | Seconds now / best |
|---|---|---|---|---|---|---|
| amount | `qwen2.5:1.5b` b20 | 80/90 | `qwen2.5:1.5b` b5 | 87/90 | +7 | 37.2 / 40.5 |
| vendor | `qwen2.5:1.5b` b10 | 61/90 | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep2.md` b20 | 90/90 | +29 | 34.2 / 85.8 |
| category | `qwen2.5:3b` b5 | 113/127 | `qwen2.5:3b` b1 | 127/127 | +14 | 100.2 / 169.5 |
| date | `qwen2.5:3b` b20 | 105/111 | `qwen2.5:3b` b10 | 109/111 | +4 | 113.3 / 113.9 |
| note | `qwen2.5:1.5b` b10 | 26/39 | `qwen2.5:3b` b1 | 32/39 | +6 | 29.7 / 148.3 |
| **all five** | | **385/457** | | **445/457** | **+60** | 314.6 / 558.0 |

The largest single request in all 56 runs was 2,381 tokens (`prompt_tokens + completion_tokens`), inside the 3,300 budget.
The best configuration fixes 60 more cells than the current team over these five seeds, with two clean cells broken
instead of 17, and spends about 49 more seconds of model time per seed. Whether every change is worth its time,
and whether the team can drop to one model, is the next step (J4 in `EXPERIMENTS.md`): the lab picks the
configuration per column, full fights pick the team.

## What the lab found

1. **Batch size matters more than model size for the lookup columns.** With five or ten rows in a request, both
   models copy a value from a neighbouring row or keep a synonym. One row per request removed every error for
   category (`qwen2.5:3b`: 127/127, 0 broken, run 55) and fixed all 33 notes that can be recovered, with one clean
   note broken (run 56; the other six dirty notes were blanked by the generator and cannot be known). Two rows per
   request was no better than five (runs 14 and 16).
2. **Rows that are already right should not reach the fixer.** Sending every vendor to the model broke 8 clean cells
   on three seeds and 10 on five (runs 2 and 48). A `route` on the vendor column sends the 31 known names past the
   fixer, so only wrong rows are asked about (0 broken in every routed run, runs 6 to 13), and asking about them one
   at a time lifted the fixer from 40 to 47 of 47 on three seeds (runs 8 and 12).
3. **`route` trims spaces before it compares**, so a name with a leading tab or trailing spaces counts as already
   right and would skip the fixer. Those rows go to a small "keep" stage that may only cut blank space at the ends.
   Skipping them instead cost 11 cells over five seeds (runs 41 and 43).
4. **Wording can make the keep stage destructive.** The first keep prompt said "remove spaces"; on two new seeds
   `qwen2.5:1.5b` read that as every space and broke 22 names ("City Cab Co" became "CityCabCo", run 34). The second
   prompt says the space between words stays; it broke 0 of 160 clean names over five seeds (run 41).
5. **Concrete example values get copied as answers.** The amount prompt's example values turn up as answers for
   other rows ("99.50" became "1234.50", runs 22 and 23). Smaller batches made it rare: one cell in five seeds at
   batch 5 (run 52) against three at batch 20 (run 47). A version
   that replaced every example with digit shapes (`prompts/lab/amount-v2.md`) fixed fewer amounts on `qwen2.5:1.5b`,
   and on `qwen2.5:3b` it wrapped every answer in extra quotes, which the grader counts as wrong (runs 25 to 27).
6. **Date is close to its ceiling at batch 10.** The `was` key in the date prompt already keeps each answer tied
   to its row; batch 10 fixed 109 of 111 dates with 0 broken (run 54); over the same five seeds batch 5 fixed 104 (runs 32
   and 36) and batch 20 fixed 105 (runs 4 and 44).

## Best configuration per column

| Column | Model | Batch | Prompt | Notes |
|---|---|---|---|---|
| amount | `qwen2.5:1.5b` | 5 | `prompts/column-locks/amount.md` | `qwen2.5:3b` at batch 10 scored the same on three seeds (run 22) |
| vendor | `qwen2.5:3b` fixer, `qwen2.5:1.5b` keep | 1 / 20 | `prompts/column-locks/vendor.md` + `prompts/lab/vendor-keep2.md` | `route by: vendor`: the 31 names go to the keep stage, everything else to the fixer |
| category | `qwen2.5:3b` | 1 | `prompts/column-locks/category.md` | runs after vendor |
| date | `qwen2.5:3b` | 10 | `prompts/column-locks/date.md` | |
| note | `qwen2.5:3b` | 1 | `prompts/column-locks/note.md` | the slowest gain: about 24 seconds per seed for about one cell |

**Against the pre-registered rule** (`EXPERIMENTS.md`: a column change goes to a full fight only if it fixes at least as
many cells as before and breaks none): vendor, category and date pass as written. Amount and note each broke one clean
cell over five seeds; the current stages broke three and two on the same seeds. They pass only if "breaks none" is
read as "breaks no more than before", which is how they are taken forward, and the full fights will show whether
those single cells repeat.

Junk and duplicate handling is not in the lab: the fights measure it directly, and all three column-locks fights kept
0 junk rows and 0 duplicates.

## Second round (J4): one model for the whole team

The best configuration above uses two models (2.92 GB). Pound for pound counts net repair per GB, so the second round
asked whether one model can do every column. Every run is on the five tuning seeds; category runs set the vendor to
its right value first (`--clean vendor`), as in the team. Runs 57 to 67 in the table below.

| Model | Size | date b10 (net/111) | category b1 (net/127) | Other columns |
|---|---|---|---|---|
| `qwen2.5:3b` | 1.93 GB | 109 (run 54) | 127 (run 55) | vendor keep at b20: 82/90, 3 rows lost (run 64); at b10: 84/90 (run 42) |
| `qwen2.5:1.5b` | 0.99 GB | 82 (run 57) | 119 (run 58) | |
| `qwen2.5-coder:1.5b` | 0.99 GB | **111** (run 59) | 103: 105 fixed, 2 broken (run 60) | amount b5 86/90, 0 broken (run 65); vendor route b1 + keep b20 82/90 (run 66); note b1 20: 25 fixed, 5 broken (run 67) |
| `gemma3:1b` | 0.81 GB | no result: a request ran past the 120-second timeout and the run stopped | 19 (run 61), 475 s | |
| `llama3.2:1b` | 1.32 GB | 0: 90 of 250 rows not answered in a usable form (run 62) | 42: 63 fixed, 21 broken (run 63) | |

What this says:

1. `gemma3:1b` and `llama3.2:1b` are out: neither repairs dates or categories, and both are several times slower per
   row than the 1.5b models.
2. `qwen2.5-coder:1.5b` is the only model under 1 GB that comes close. It is the best date model measured (111/111),
   and as good as `qwen2.5:1.5b` on amounts, but weaker on categories (103 against 127 for `qwen2.5:3b`) and on notes.
   Summed over the five columns it nets about 402 cells on these seeds, against about 445 for the two-model
   configuration and about 440 for `qwen2.5:3b` alone.
3. For `qwen2.5:3b` alone, the vendor keep stage works better at 10 rows per request than at 20.

These sums are lab estimates. Three candidate teams go to full fights on the five tuning seeds: `teams/max-delta.yml`
(the two-model configuration), `teams/one-model-3b.yml` and `teams/one-model-coder.yml`. The keep prompt used by
the teams is `prompts/column-locks/vendor-keep.md`, a copy of `prompts/lab/vendor-keep2.md`.

## Third round (J6b): the duplicate sweep

The ablation (ABLATION.md) found two runs on seed 886617 that kept one duplicate copy although both `sweep` stages were
in the team. The request logs show why: `sweep` replies left out 14 to 17 of 60 rows. A row missing from a reply keeps
no `drop` mark, so a duplicate copy in that row stays unless the second sweep marks it.

- Script: [`lab/sweep_lab.py`](lab/sweep_lab.py), run from the root of a kit checkout. It runs only the sweep stages
  through the referee's own `run_team`, so the message, `max_tokens`, parsing, merging and drop rules are the kit's.
  Rows: `ROWS=50`, preset `medium`, junk rows removed (as after the junk stages), duplicate copies kept.
- Score: **lost** = rows left out of a reply (the card's "unparsed"), per sweep stage; **dup kept** = duplicate copies
  still there after both sweeps; real ids lost; seconds; the largest `total_tokens` of one request.
- Each configuration ran the five tuning seeds twice (10 runs, 574 rows into the first sweep). One change at a time
  against the v2 sweep.
- Looking at the replies showed the cause: the 1.5b model treats the list as a choice and returns objects only for some
  rows, all with `"drop": true`. It does not cut the reply short (`finish_reason` was `stop`, about 100 tokens).

| Configuration | Model | Prompt (sha) | Batches | Lost, first sweep | Lost, second sweep | Dup kept | Real ids lost | Seconds | Max tokens |
|---|---|---|---|---|---|---|---|---|---|
| v2 (as in the team) | `qwen2.5:1.5b` | `sweep.md` (80e6843046de) | 15, 12 | 90 / 574 | 39 / 505 | 0 | 0 | 107.5 | 1308 |
| **prompt asks for one object per row** | `qwen2.5:1.5b` | `sweep-every-row.md` (a190cf370798) | 15, 12 | **13 / 574** | **0 / 501** | 0 | 0 | 118.4 | 1357 |
| coder model | `qwen2.5-coder:1.5b` | `sweep.md` (80e6843046de) | 15, 12 | 5 / 574 | 4 / 500 | 0 | 0 | 137.7 | 1328 |
| 3b model | `qwen2.5:3b` | `sweep.md` (80e6843046de) | 15, 12 | 5 / 574 | 9 / 500 | 0 | 0 | 683.5 | 2200 |
| smaller batches | `qwen2.5:1.5b` | `sweep.md` (80e6843046de) | 8, 6 | 57 / 574 | 18 / 502 | 0 | 0 | 119.0 | 802 |

No configuration kept a duplicate in the lab, so the lab measures the risk through lost rows. The new prompt loses the
fewest rows of the configurations that add no model weights: the coder model loses fewer in the first sweep but adds
0.99 GB to the team, and the 3b model is six times slower. The prompt goes to full fights as `teams/column-locks-v3.yml`
(v2 with only the sweep prompt changed). In `lab/sweep-results.jsonl` the file is named `sweep-every-row.md` (same sha;
it was `sweep-v3.md` in the lab folder). The first line there is a three-run smoke test of the v2 sweep on 886617.

Rerun the winning line from the repository root:

```
LAB_OUT=/tmp/sweep.jsonl uv run python evidence/lab/sweep_lab.py 886617,961767,10972,331356,475653 2 every-row \
  qwen2.5:1.5b:15:prompts/column-locks/sweep-every-row.md qwen2.5:1.5b:12:prompts/column-locks/sweep-every-row.md
```

## Fourth round (J7, first part): a fallback team with no single-voter `vote` and no sweep of every row

The submitted team relies on two documented referee behaviours: a `vote` stage with one voter (it may change only its
column), and a `sweep` that marks every row `"drop": true` (the referee keeps one copy of each id and refuses the rest).
If the kit's `main` starts refusing either, the team fails to load or keeps duplicates. `teams/no-vote-fallback.yml` has
neither. This round built it in the lab; its fights follow in the second part of J7.

- Columns: the same prompts as the submitted team, each in a `map` stage. A `map` applies only the keys a reply carries,
  and the prompts ask for `id` plus one column.
- Duplicates: the hard part. The copies of a duplicate are spread over the shuffled file, so a check in batches of 20
  rarely sees both. Once vendors are clean (after the vendor stages), both copies share a vendor, so a `route` by vendor
  sends each category's four vendors to its own `map` stage (about 7 rows per slice). In the one traced run (first
  candidate, seed 886617), 9 of the 10 duplicate copies reached a slice that also held their other copy.
- A finding about the referee that shaped the prompt: in one reply, every copy of an id takes the first answer that
  carries that id. A prompt that asks for "drop" only on the second copy cannot work. The prompt asks for the ids that
  are on two rows, and the referee keeps one copy when every copy in the slice is marked.
- Script: [`lab/repeats_lab.py`](lab/repeats_lab.py) runs only the vendor route and the duplicate stages through the
  referee's own `run_team`, on the five tuning seeds twice (10 runs, 74 duplicate copies), with junk removed and every
  vendor set to its clean name. Optional `passes` repeats the route and the check. Results in
  [`lab/repeats-results.jsonl`](lab/repeats-results.jsonl). Seconds include loading a model that was not in memory.

| Configuration | Model | Prompt (sha) | Passes | Dup kept (of 74) | Real ids lost | Rows left out | Drops refused | Seconds | Max tokens |
|---|---|---|---|---|---|---|---|---|---|
| one object per row, "drop" on repeated ids | `qwen2.5:1.5b` | `no-vote-fallback/repeated-ids.md` (1215fff9ff8c) | 1 | 42 | 0 | 48 | 83 | 55.7 | 1255 |
| same | `qwen2.5:3b` | same | 1 | 33 | 0 | 14 | 64 | 241.8 | 1962 |
| list only the repeated ids | `qwen2.5:1.5b` | `lab/repeated-ids-only.md` (d95728a92f87) | 1 | 31 | 0 | 224 | 249 | 44.4 | 1153 |
| same | `qwen2.5:3b` | same | 1 | 15 | 0 | 159 | 242 | 259.1 | 1856 |
| same | `qwen2.5:3b` | same | 2 | 12 | 0 | 388 | 489 | 450.2 | 1920 |
| rows pasted twice, list their ids | `qwen2.5:1.5b` | `no-vote-fallback/same-row-twice.md` (8cea112d8734) | 1 | 18 | 0 | 190 | 272 | 44.2 | 1202 |
| same | `qwen2.5:3b` | same | 1 | 5 | 0 | 249 | 187 | 67.5 | 1204 |
| **same, twice** | `qwen2.5:3b` | same | **2** | **1** | 0 | 498 | 433 | 125.7 | 1221 |

The traced replies of the first configuration show why it failed: the 1.5b model returned each id once (it merged the
two copies itself) and put `"drop": true` on rows that were not repeated. "Rows left out" is expected to be high for the
prompts that list only repeated ids, because unique rows are meant to be left out; those rows go on unchanged. The
referee refused every drop of a real row, so no real id was lost in any configuration. The refused drops are counted on
the card ("Real rows a model tried to delete (refused)") and cost nothing under the current referee; if a later referee
charges for them, this team would be hit too, and that risk is written down here rather than hidden.

Whole team, [`lab/team_lab.py`](lab/team_lab.py) (every stage, no stock team, the referee's own `grade()`), three tuning
seeds, results in [`lab/team-results.jsonl`](lab/team-results.jsonl). The label `no-vote-fallback-v2-tala3` there means
the second fallback candidate, not column-locks v2.

| Team (card sha) | Net repair 886617 / 961767 / 10972 | Mean | Broken | Dup kept | Junk kept | Dropped | Failed | Seconds per run | Max tokens |
|---|---|---|---|---|---|---|---|---|---|
| fallback, first candidate (f83261f2ee81) | 77.0 / 82.2 / 85.9 % | 81.7 % | 8 | 17 | 0 | 0 | 0 | 154.4 | 1422 |
| **fallback, as committed (e48657cb2e50)** | 92.0 / 94.4 / 92.4 % | **92.9 %** | 11 | **0** | 0 | 0 | 0 | 148.3 | 1422 |
| `team.yml` (column-locks v2, b9e30f6c4bf1) | 96.6 / 95.6 / 97.8 % | 96.7 % | 2 | 0 | 0 | 0 | 0 | 129.4 | 1406 |

The lab number for `team.yml` on 886617 and 10972 is the same as in its fights (96.6 % and 97.8 %), so the whole-team
lab tracks a fight closely. The fallback is 3.7 points below the submitted team and slower, and it is kept only as
insurance. Rerun from the repository root:

```
uv run python evidence/lab/repeats_lab.py teams/no-vote-fallback.yml 886617,961767,10972,331356,475653 2 \
  same-row-twice-3b-2pass qwen2.5:3b prompts/no-vote-fallback/same-row-twice.md 2
uv run python evidence/lab/team_lab.py teams/no-vote-fallback.yml 886617,961767,10972 fallback
```

## Fifth round (2026-11-30): `date` at batch 1

The held-out fights repaired the `date` column less often (75.0 to 100 %) than the tuning fights (95.7 to 100 %), and the lab had
never tried batch 1 for it. One candidate, batch 1 with the same prompt, was pre-registered in [EXPERIMENTS.md](EXPERIMENTS.md)
(Deviations, 2026-11-30) with this lab step first: batch 1 must fix at least as many dates as batch 10 and break none. Both batch
sizes were run back to back on the five tuning seeds (runs 68 and 69):

| Configuration | Fixed | Broken | Net | Seconds | Requests | Max tokens |
|---|---|---|---|---|---|---|
| `qwen2.5:3b` b1 | 107/111 | 0/139 | 107 | 156.6 | 250 | 514 |
| `qwen2.5:3b` b10 | 109/111 | 0/139 | 109 | 120.2 | 25 | 1575 |

Batch 1 fixed two dates fewer than batch 10, so the candidate stops here and never goes to a full fight; `team.yml` keeps
`date` at batch 10. Batch 1 left four day-first dates such as `20/12/2026` unchanged or only changed the separator; batch 10 missed
two dates by writing a wrong month or day (`23/4/2026` became `2026-03-04`). Runs 32 and 36 already showed that a smaller batch
does not move this column in one direction.

## Sixth round (2026-12-02): `date` at batch 1 on the old held-out seeds

The fifth round compared the two batch sizes on the tuning seeds, where batch 10 already repaired 95.7 to 100 % of dates. The
weak `date` results were on the held-out seeds, so the same comparison was pre-registered again there
([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02): batch 1 must fix at least as many dates as batch 10 and break none.
Both were run back to back on the five old held-out seeds (588998, 257837, 988644, 39782, 547456; runs 70 and 71):

| Configuration | Fixed | Broken | Net | Seconds | Requests | Max tokens |
|---|---|---|---|---|---|---|
| `qwen2.5:3b` b10 | 91/93 | 0/157 | 91 | 121.5 | 25 | 1410 |
| `qwen2.5:3b` b1 | 91/93 | 0/157 | 91 | 143.2 | 250 | 516 |

Batch 1 fixed as many dates as batch 10 and broke none, so the candidate passes the lab step and goes to the paired fights. The
lab does not show the gap the fights showed on these seeds: here batch 10 also fixed 91 of 93. The lab sends each row once, after
junk and duplicate removal, in file order; a fight's `date` stage sees the rows the earlier stages left.

## Seventh round (2026-12-02): `amount` and `vendor-keep`, on the cells the final file still loses

[CEILING.md](CEILING.md) lists every cell the final file (`afb649d56e1e`) lost in its eight laptop runs. Most were in two stages
that send several rows per request to `qwen2.5:1.5b`: `amount` (five rows; two wrong answers were example values copied from the
prompt, as finding 5 above describes) and `vendor-keep` (fifteen rows; one clean vendor became the neighbouring row's). Finding 1
already showed that one row per request stops copying between rows for the lookup columns. This round measures the same for
these two stages, prompts unchanged, on the sixteen seeds already looked at: the five tuning seeds, the five old held-out seeds,
the five held-out seeds of 2026-11-30 and 12345 (800 rows). The vendor runs use the team's route and `vendor-fix` stage
(`qwen2.5:3b`, one row per request) and vary only the keep stage. The new held-out seeds of the pre-registered comparison
([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02) were not used.

| Run | Configuration | Fixed | Broken | Rows not answered | Net | Seconds | Requests | Max tokens |
|---|---|---|---|---|---|---|---|---|
| 72 | `amount`, `qwen2.5:1.5b` b5 (the final file) | 276/284 | 2/516 | 0 | 274 | 142.4 | 160 | 823 |
| 73 | `amount`, `qwen2.5:3b` b1 | 283/284 | 0/516 | 0 | 283 | 304.8 | 800 | 510 |
| 74 | `amount`, `qwen2.5:1.5b` b1 | 282/284 | 0/516 | 0 | 282 | 209.1 | 800 | 539 |
| 75 | `amount`, `qwen2.5:3b` b5 | 257/284 | 20/516 | 0 | 237 | 223.2 | 160 | 828 |
| 76 | `vendor-keep` b15 (the final file) | 261/263 | 2/537 | 9 | 259 | 278.0 | 276 | 1395 |
| 77 | `vendor-keep` b1 | 262/263 | 0/537 | 0 | 262 | 445.6 | 800 | 549 |
| 78 | `vendor-keep` b5 | 259/263 | 0/537 | 0 | 259 | 291.1 | 351 | 592 |

Both stages lose their errors at one row per request. `amount` at batch 1 fixed 282 of 284 and broke nothing, against 276 and 2
at batch 5; `qwen2.5:3b` at batch 1 fixed one amount more but took 46 % longer, and `qwen2.5:3b` at batch 5 broke 20 clean
amounts, so the batch size, not the model, is what matters here. `vendor-keep` at batch 1 broke nothing, left no row unanswered
and fixed 262 of 263, against 2 broken, 9 rows unanswered and 261 fixed at batch 15; batch 5 broke nothing but fixed 259. The
cost is time: about 4 seconds per fight for `amount` and 10 for `vendor-keep`. The candidate (`amount` and `vendor-keep` both at
batch 1, `teams/column-locks-v5.yml`) goes to the paired fights on the new held-out seeds.

## Eighth round (2026-12-02): the date guard and the every-row sweep, on the cells the final file still loses

The final file (`45997c765a7b`) lost three day-first dates written day-month-year in its nine runs (the date prompt already
says how to read them; the model does not always follow it), and its fresh-clone rehearsal kept one duplicate row because both
sweeps left the same id unread. Both changes were measured on their own here, on the 22 seeds already looked at (the 16 of the
seventh round, the five held-out seeds of the T5 comparison and its rehearsal seed 919241), before any fight; the rules for
taking them were written first ([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02).

Dates, `qwen2.5:3b` at one row per request (1,100 rows, 453 dirty dates, 647 clean):

| Run | Prompt | Fixed | Broken | Net | Seconds | Max tokens |
|---|---|---|---|---|---|---|
| 79 | `column-locks/date.md` (the final file) | 446/453 | 0/647 | 446 | 649.4 | 517 |
| 80 | `lab/date-guard.md`: every answer starts with 2026- and is ten characters long | 453/453 | 0/647 | 453 | 650.7 | 548 |
| 81 | `lab/date-guard-example.md`: the same guard and one day-first example | 451/453 | 0/647 | 451 | 645.5 | 581 |

Duplicate sweeps, `qwen2.5:1.5b`, batches of 15 and 12, one run per seed ([lab/sweep_lab.py](lab/sweep_lab.py)):

| Sweep prompt | Rows unread, first sweep | Rows unread, second sweep | Duplicates kept | Real ids lost | Seconds |
|---|---|---|---|---|---|
| `sweep.md` (the final file) | 125 / 1259 | 101 / 1105 | 0 | 0 | 298.1 |
| `sweep-every-row.md` | 20 / 1259 | 5 / 1102 | 0 | 0 | 276.7 |

The guard alone fixed every dirty date on these seeds and broke none; with the example added, two dates stayed wrong, so the
guard without an example value is taken. The every-row sweep left far fewer rows unread in both sweeps, kept no duplicate and
was not slower. Neither lab can show a kept duplicate directly (none of the 44 sweep runs kept one); the unread rows are the risk
measure, as in the third round. Both go to the paired fights as `teams/column-locks-v6.yml`.

## Ninth round (2026-12-02): Pound for pound, and the category route

The judging page counts net repair per GB of model weights and the seconds taken. The final file runs four column stages and the
two junk stages on `qwen2.5:3b`. This round measured each of those column stages on `qwen2.5:1.5b`, and `date` also on
`qwen2.5-coder:1.5b`, with the final file's prompts and one row per request, with `qwen2.5:3b` on the same rows in the same round as
the baseline (`date` on `qwen2.5:3b` is run 80). All on the 22 seeds already looked at; `category` with the vendor set right
first, `vendor-fix` behind the vendor route with `vendor-keep` on `qwen2.5:1.5b`, as in the team. The rule was written before any
of these runs ([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02): a stage moves only if it fixes at least as many cells as
on `qwen2.5:3b` and breaks no more.

| Stage (dirty / clean cells) | `qwen2.5:3b`, the baseline | `qwen2.5:1.5b` | `qwen2.5-coder:1.5b` |
|---|---|---|---|
| `date` (453 / 647) | 453 fixed, 0 broken (run 80) | 318 fixed, 0 broken (run 82) | 453 fixed, 0 broken (run 86) |
| `category` (540 / 560) | 538 fixed, 0 broken (run 87) | 505 fixed, 2 broken (run 83) | |
| `note` (160 / 940; 139 can be recovered) | 139 fixed, 1 broken (run 88) | 117 fixed, 4 broken (run 84) | |
| `vendor-fix` (370 / 730) | 369 fixed, 0 broken (run 89) | 352 fixed, 0 broken (run 85) | |

No stage moves to `qwen2.5:1.5b`. `qwen2.5-coder:1.5b` fixes every date, but the rule moves `date` to it only when that takes
`qwen2.5:3b` out of the team, and with the other three stages staying it would not. So the Pound for pound step has no candidate,
and no fight was run for it. The seconds of runs 85 and 86 include time the GPU shared with the diagnosis runs of the tenth round;
no rule uses them.

The category route (run 90, [lab/route_lab.py](lab/route_lab.py) with `teams/lab-category-route.yml`) sends every known vendor to
a stage on `qwen2.5:1.5b` whose prompt states its category, up to 20 rows per request. It fixed 486 of the 540 dirty categories and
broke none, against 538 for the current stage on `qwen2.5:3b` (run 87), in 175 requests and 151.6 seconds against 1,100 requests
and 741.0 seconds. Under its rule there is no candidate either. A logged diagnosis run on two of the seeds (not a decision run)
shows why: in most replies the model wrote the stated category for every row, but for some rows it copied the value already in the
column when that value was a plausible word (`supermarket`, `food shopping`, `leisure`, `Office`), a blank, or an amount the swap
had moved there, although the prompt says to replace whatever the column holds.

## Tenth round (2026-12-02): prompts made for the small model

The Pound for pound step asks whether the `qwen2.5:3b` stages can run on `qwen2.5:1.5b`. Before its own lab finished, one
diagnosis run (not a decision run, and not one of the numbered runs below) put `date-guard.md` on `qwen2.5:1.5b`, one row per
request, on six of the seen seeds (886617, 961767, 10972, 331356, 475653, 588998) and printed every date it got wrong: 86 of 127
dirty dates fixed, none of the 173 clean ones broken. The misses are of two kinds. Most are the right month and day written in
the wrong shape: `June 6, 2026` came back as `20260606`, `26 Mar 2026` as `2026.03.26`, and `20261103` was left as it was. The
rest are slash dates read day first although the first number is 12 or less: `01/08/2026` came back as `2026-08-01`.

So two date prompts were written for that model, one for each way of telling it: `lab/date-steps.md` asks for the month and the
day first and builds the date from them; `lab/date-format.md` gives one worked example per form. The note column gets a route
like the category's (`teams/lab-note-route.yml`): every value the generator can leave in a note goes to a stage whose prompt
states its one right note. The rules for taking any of them were written before their runs ([EXPERIMENTS.md](EXPERIMENTS.md),
Deviations, 2026-12-02).

Results on the 22 seeds (runs 91 to 93), against the `qwen2.5:3b` baselines of the ninth round:

| Change | Result | `qwen2.5:3b` | Taken |
|---|---|---|---|
| note route (run 91) | 130 of 160 fixed, 1 broken; 178 requests, 226.7 s | 139 of 160, 1 broken (run 88); 1,100 requests, 663.0 s | no |
| `lab/date-steps.md` on `qwen2.5:1.5b` (run 92) | 442 of 453 fixed, 0 broken | 453, 0 (run 80) | no |
| `lab/date-format.md` on `qwen2.5:1.5b` | no result: near the end of the run Ollama answered one request with HTTP 500 (its log shows the task cancelled) and the lab script stopped | 453, 0 | no |
| `lab/vendor-steps.md` on `qwen2.5:1.5b` (run 93) | 361 of 370 fixed, 0 broken, 1 row unread | 369, 0 (run 89) | no |

The date prompt written for the small model took it from 318 to 442 of 453 dates, and the vendor prompt from 352 to 361 of 370, but
neither reaches `qwen2.5:3b`. The note route lost notes the way the category route lost categories. Nothing passes, so the step has
no candidate.

## Eleventh round (2026-12-02): fixed answers the small model cannot copy over

The category route and the note route lost cells the same way. In most replies `qwen2.5:1.5b` wrote the answer its prompt states for
every row, but for some rows it copied the value already in the column when that looked like a fair answer (`supermarket` for a
grocery, `leisure` for a cinema). Two prompt sets for the same stages, both written before their runs: the `-list` prompts name every
form the generator can leave in the column and say none of them is kept; the `-was` prompts also ask for the old value under "was"
before the answer, so the copy has a place to go. The rules for taking either are in [EXPERIMENTS.md](EXPERIMENTS.md) (Deviations,
2026-12-02).

Results on the 22 seeds (runs 94 to 97), against the `qwen2.5:3b` stages of the ninth round:

| Route and prompts | Fixed | Broken | Rows unread | Requests | Seconds | `qwen2.5:3b` stage |
|---|---|---|---|---|---|---|
| category, `-list` (run 94) | 485 of 540 | 0 | 1 | 175 | 154.2 | 538 of 540, 0 broken (run 87) |
| note, `-list` (run 95) | 129 of 160 | 1 | 0 | 178 | 158.2 | 139 of 160, 1 broken (run 88) |
| category, `-was` (run 96) | 528 of 540 | 1 | 4 | 175 | 207.8 | 538, 0 |
| note, `-was` (run 97) | 134 of 160 | 1 | 0 | 178 | 236.1 | 139, 1 |

Naming every form changed nothing (485 and 129 against 486 and 130 with the first prompts). Asking for the old value first helped a
lot (528 categories, 134 notes) but neither reaches the `qwen2.5:3b` stage, so neither route goes on and the step has no candidate.
Its addition, `vendor-fix` on `qwen2.5-coder:1.5b`, was stopped before its first run finished: it could only matter if
`qwen2.5:3b` left the team, which needed both routes to pass.

## Twelfth round (2026-12-02): the routes on `qwen2.5:3b`

The two routes cut the category and note stages from 50 requests each per fight to about eight, but on `qwen2.5:1.5b` they lost
cells. This round runs them unchanged with every stage on `qwen2.5:3b`, which the team loads anyway, so a pass costs no weights and
saves request seconds. The rules were written before the runs ([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02).

Results on the 22 seeds (runs 98 and 99): the category route fixed 441 of 540 with 10 rows unread (538 needed), the note route 116 of
160 with 3 broken and 6 rows unread (139 needed). `qwen2.5:3b` at 20 rows per request kept more old values than `qwen2.5:1.5b` did,
and lost rows besides. Neither route goes on; the step has no candidate.

## Thirteenth round (2026-12-02): the `-was` fixed answers, one row per request

On `qwen2.5:3b` the routes did worse than on `qwen2.5:1.5b` (twelfth round), so the copying comes from putting many rows in one
request. This round keeps the `-was` prompts and `qwen2.5:1.5b` and sends one row per request, as the current stages do. The rules
were written before the runs ([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02).

Results on the 22 seeds (runs 100 and 101): the category route fixed 490 of 540 (538 needed) and the note route 132 of 160 with
none broken (139 needed), each in 1,100 requests. One row per request did not stop the copying: the category route did worse than
the same prompts at 20 rows per request (528, run 96). Neither goes on.

What the six Pound for pound steps show, all on the same 22 seeds: on `qwen2.5:1.5b` the final file's prompts lose cells in every
column (ninth round); prompts written for that model close part of the gap (dates 318 to 442 of 453, vendors 352 to 361 of 370) but
not all of it (tenth round); and fixed-answer routes, which cut 50 requests per column to about eight, lose cells to the model
keeping a plausible old value, on either model and at either batch size (ninth, eleventh to thirteenth rounds). The two-model file
stays: every smaller or faster configuration measured lost cells it keeps.

## Fourteenth round (2026-12-02): one model

Net repair per GB divides by every model the team loads. The final file loads `qwen2.5:1.5b` for four stages besides `qwen2.5:3b`,
so it carries 2.92 GB where the stock team carries 1.93. This round measures those four stages on `qwen2.5:3b`, with the same prompts
and batch sizes: `vendor-keep` behind the vendor route, and the two sweeps (`amount` on both models is already in the seventh round,
runs 73 and 74). The rules were written before the runs ([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02).

Results on the 22 seeds:

| Stage on `qwen2.5:3b` | Result | On `qwen2.5:1.5b`, in the final file |
|---|---|---|
| `vendor-keep` behind the vendor route, `vendor-fix` as it is (run 102) | 368 of 370 dirty vendors fixed, none broken | 369, none broken (run 89) |
| `sweep` and `sweep-again`, 15 and 12 rows, `sweep-every-row.md` ([lab/sweep-results.jsonl](lab/sweep-results.jsonl)) | 66 of 1,259 and 31 of 1,104 rows unread, no duplicate kept, no real id lost, 899.4 s, largest request 3,132 tokens | 20 and 5 unread, none kept or lost, 276.7 s (eighth round) |
| `amount`, one row per request (seventh round, 16 seeds) | 283 of 284, none broken (run 73) | 282, none broken (run 74) |

`vendor-keep` on `qwen2.5:3b` was one cell short, and the sweeps on `qwen2.5:3b` left almost four times as many rows unread (97
against 25): an unread row is where a duplicate copy can slip through, which is what kept duplicates in the earlier files. Their
largest request also came within 170 tokens of the 3,300 limit. The step has no candidate, and the team keeps both models.

## Fifteenth round (2026-12-02): one model, second try

The one-model step failed on two jobs rather than on the columns: the sweeps on `qwen2.5:3b` left 97 rows unread at 15 and 12 rows
per request, and `vendor-keep` on `qwen2.5:3b` was one vendor short. This round measures those jobs done another way on the same
model: one sweep at one row per request, and `vendor-fix` on every row with no route and no keep stage. The rules were written before
the runs ([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02).

Results on the 22 seeds:

| Job on `qwen2.5:3b` | Result | The final file |
|---|---|---|
| one sweep, one row per request ([lab/sweep-results.jsonl](lab/sweep-results.jsonl)) | 0 of 1,259 rows unread, no duplicate kept, no real id lost, 923.2 s, largest request 397 tokens | two sweeps on `qwen2.5:1.5b`: 25 unread, none kept or lost, 276.7 s |
| `vendor-fix` on every row, no route, no keep stage (run 103) | 368 of 370 dirty vendors fixed, 1 clean vendor broken, 1 row unread | 369 of 370, none broken (run 89) |

One row per request ended the unread sweep rows on `qwen2.5:3b`, so the sweep is no longer what keeps the second model. The vendor
column is: `qwen2.5:3b` alone repaired 368 of 370 vendors in both arrangements, against 369 with `vendor-keep` on `qwen2.5:1.5b`.
The step has no candidate under its rule.

## Every run

| Run | Column | Label | Configuration | Prompt (sha) | Seeds | Fixed | Broken | Lost | Net | Seconds | Max tokens |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | amount | base | `qwen2.5:1.5b` b20 | `column-locks/amount.md` (edb6c2c0612f) | 3 | 50/55 | 1/95 | 3 | 49 | 30.0 | 1982 |
| 2 | vendor | base | `qwen2.5:1.5b` b10 | `column-locks/vendor.md` (4277e78576c1) | 3 | 36/47 | 8/103 | 2 | 28 | 20.8 | 1110 |
| 3 | note | base | `qwen2.5:1.5b` b10 | `column-locks/note.md` (e1073a774b36) | 3 | 15/22 | 2/128 | 0 | 13 | 19.0 | 1012 |
| 4 | date | base | `qwen2.5:3b` b20 | `column-locks/date.md` (0f1030360a62) | 3 | 68/71 | 0/79 | 2 | 68 | 73.3 | 2378 |
| 5 | category | base | `qwen2.5:3b` b5 | `column-locks/category.md` (2afeb8be0344) | 3 | 66/74 | 2/76 | 0 | 64 | 55.8 | 943 |
| 6 | vendor | route-skip | `qwen2.5:1.5b` b5 route (canonical rows skip) | `column-locks/vendor.md` (4277e78576c1) | 3 | 33/47 | 0/103 | 0 | 33 | 6.2 | 728 |
| 7 | vendor | route-keep15 | `qwen2.5:1.5b` b5 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 3 | 39/47 | 0/103 | 2 | 39 | 20.7 | 1676 |
| 8 | vendor | route-keep15-fix3b | `qwen2.5:3b` b5 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 3 | 40/47 | 0/103 | 2 | 40 | 37.0 | 1679 |
| 9 | vendor | route-keep15-fix2 | `qwen2.5:1.5b` b5 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `lab/vendor-fix2.md` (da7ea0bc6498) | 3 | 34/47 | 0/103 | 2 | 34 | 30.7 | 1676 |
| 10 | vendor | route-keep15-fix2-3b | `qwen2.5:3b` b5 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `lab/vendor-fix2.md` (da7ea0bc6498) | 3 | 34/47 | 0/103 | 2 | 34 | 31.2 | 1676 |
| 11 | vendor | route-keep15-b1 | `qwen2.5:1.5b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 3 | 44/47 | 0/103 | 2 | 44 | 36.1 | 1676 |
| 12 | vendor | route-keep15-3b-b1 | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 3 | 47/47 | 0/103 | 1 | 47 | 46.4 | 1781 |
| 13 | vendor | route-keep15-fix2-3b-b1 | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `lab/vendor-fix2.md` (da7ea0bc6498) | 3 | 45/47 | 0/103 | 2 | 45 | 44.7 | 1757 |
| 14 | category | clean-vendor | `qwen2.5:3b` b5 | `column-locks/category.md` (2afeb8be0344) | 3 | 65/74 | 2/76 | 0 | 63 | 62.5 | 981 |
| 15 | category | clean-vendor-b1 | `qwen2.5:3b` b1 | `column-locks/category.md` (2afeb8be0344) | 3 | 74/74 | 0/76 | 0 | 74 | 100.3 | 483 |
| 16 | category | clean-vendor-b2 | `qwen2.5:3b` b2 | `column-locks/category.md` (2afeb8be0344) | 3 | 66/74 | 4/76 | 0 | 62 | 75.1 | 601 |
| 17 | category | clean-vendor-15b-b1 | `qwen2.5:1.5b` b1 | `column-locks/category.md` (2afeb8be0344) | 3 | 69/74 | 0/76 | 0 | 69 | 65.1 | 613 |
| 18 | note | b1 | `qwen2.5:1.5b` b1 | `column-locks/note.md` (e1073a774b36) | 3 | 14/22 | 1/128 | 0 | 13 | 47.5 | 372 |
| 19 | note | 3b-b1 | `qwen2.5:3b` b1 | `column-locks/note.md` (e1073a774b36) | 3 | 19/22 | 0/128 | 0 | 19 | 85.7 | 382 |
| 20 | note | 3b-b5 | `qwen2.5:3b` b5 | `column-locks/note.md` (e1073a774b36) | 3 | 16/22 | 6/128 | 0 | 10 | 32.3 | 637 |
| 21 | note | 3b-b10 | `qwen2.5:3b` b10 | `column-locks/note.md` (e1073a774b36) | 3 | 17/22 | 2/128 | 2 | 15 | 31.0 | 1017 |
| 22 | amount | b10 | `qwen2.5:1.5b` b10 | `column-locks/amount.md` (edb6c2c0612f) | 3 | 47/55 | 5/95 | 0 | 42 | 23.1 | 1210 |
| 23 | amount | b5 | `qwen2.5:1.5b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 3 | 55/55 | 1/95 | 0 | 54 | 24.2 | 816 |
| 24 | amount | 3b-b10 | `qwen2.5:3b` b10 | `column-locks/amount.md` (edb6c2c0612f) | 3 | 55/55 | 1/95 | 0 | 54 | 38.4 | 1222 |
| 25 | amount | v2-b10 | `qwen2.5:1.5b` b10 | `lab/amount-v2.md` (85235e2f7830) | 3 | 50/55 | 0/95 | 0 | 50 | 23.6 | 1119 |
| 26 | amount | v2-b5 | `qwen2.5:1.5b` b5 | `lab/amount-v2.md` (85235e2f7830) | 3 | 47/55 | 0/95 | 0 | 47 | 26.1 | 893 |
| 27 | amount | v2-3b-b5 | `qwen2.5:3b` b5 | `lab/amount-v2.md` (85235e2f7830) | 3 | 0/55 | 61/95 | 55 | -61 | 40.5 | 732 |
| 28 | amount | b5-repeat | `qwen2.5:1.5b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 3 | 54/55 | 1/95 | 0 | 53 | 24.2 | 816 |
| 29 | amount | b5-otherseeds | `qwen2.5:1.5b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 3 | 55/56 | 1/94 | 0 | 54 | 23.8 | 816 |
| 30 | amount | b20-otherseeds | `qwen2.5:1.5b` b20 | `column-locks/amount.md` (edb6c2c0612f) | 3 | 53/56 | 2/94 | 2 | 51 | 22.7 | 1999 |
| 31 | date | 3b-b10 | `qwen2.5:3b` b10 | `column-locks/date.md` (0f1030360a62) | 3 | 69/71 | 0/79 | 0 | 69 | 68.0 | 1414 |
| 32 | date | 3b-b5 | `qwen2.5:3b` b5 | `column-locks/date.md` (0f1030360a62) | 3 | 71/71 | 0/79 | 0 | 71 | 68.9 | 903 |
| 33 | amount | confirm | `qwen2.5:1.5b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 2 | 34/35 | 0/65 | 0 | 34 | 16.1 | 816 |
| 34 | vendor | confirm | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 2 | 43/43 | 22/57 | 1 | 21 | 37.7 | 1688 |
| 35 | category | confirm | `qwen2.5:3b` b1 | `column-locks/category.md` (2afeb8be0344) | 2 | 53/53 | 0/47 | 0 | 53 | 66.9 | 485 |
| 36 | date | confirm | `qwen2.5:3b` b5 | `column-locks/date.md` (0f1030360a62) | 2 | 33/40 | 0/60 | 0 | 33 | 46.3 | 905 |
| 37 | note | confirm | `qwen2.5:3b` b1 | `column-locks/note.md` (e1073a774b36) | 2 | 14/17 | 0/83 | 0 | 14 | 60.4 | 386 |
| 38 | vendor | confirm-base | `qwen2.5:1.5b` b10 | `column-locks/vendor.md` (4277e78576c1) | 2 | 37/43 | 0/57 | 0 | 37 | 14.2 | 1112 |
| 39 | category | confirm-base | `qwen2.5:3b` b5 | `column-locks/category.md` (2afeb8be0344) | 2 | 50/53 | 1/47 | 0 | 49 | 36.5 | 950 |
| 40 | note | confirm-base | `qwen2.5:1.5b` b10 | `column-locks/note.md` (e1073a774b36) | 2 | 12/17 | 0/83 | 0 | 12 | 13.0 | 1008 |
| 41 | vendor | keep2-15b-b20 | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep2.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 5 | 90/90 | 0/160 | 1 | 90 | 87.1 | 1808 |
| 42 | vendor | keep2-3b-b10 | `qwen2.5:3b` b1 route + keep `qwen2.5:3b` `vendor-keep2.md` b10 | `column-locks/vendor.md` (4277e78576c1) | 5 | 84/90 | 0/160 | 0 | 84 | 100.1 | 952 |
| 43 | vendor | route-skip-3b-b1 | `qwen2.5:3b` b1 route (canonical rows skip) | `column-locks/vendor.md` (4277e78576c1) | 5 | 79/90 | 0/160 | 0 | 79 | 60.7 | 473 |
| 44 | date | confirm-base | `qwen2.5:3b` b20 | `column-locks/date.md` (0f1030360a62) | 2 | 37/40 | 0/60 | 1 | 37 | 44.8 | 2381 |
| 45 | date | confirm | `qwen2.5:3b` b10 | `column-locks/date.md` (0f1030360a62) | 2 | 40/40 | 0/60 | 0 | 40 | 45.1 | 1398 |
| 46 | amount | confirm-base | `qwen2.5:1.5b` b20 | `column-locks/amount.md` (edb6c2c0612f) | 2 | 33/35 | 2/65 | 0 | 31 | 15.0 | 1999 |
| 47 | amount | final-base | `qwen2.5:1.5b` b20 | `column-locks/amount.md` (edb6c2c0612f) | 5 | 83/90 | 3/160 | 3 | 80 | 37.2 | 1999 |
| 48 | vendor | final-base | `qwen2.5:1.5b` b10 | `column-locks/vendor.md` (4277e78576c1) | 5 | 71/90 | 10/160 | 2 | 61 | 34.2 | 1112 |
| 49 | category | final-base | `qwen2.5:3b` b5 | `column-locks/category.md` (2afeb8be0344) | 5 | 115/127 | 2/123 | 0 | 113 | 100.2 | 946 |
| 50 | date | final-base | `qwen2.5:3b` b20 | `column-locks/date.md` (0f1030360a62) | 5 | 105/111 | 0/139 | 4 | 105 | 113.3 | 2381 |
| 51 | note | final-base | `qwen2.5:1.5b` b10 | `column-locks/note.md` (e1073a774b36) | 5 | 28/39 | 2/211 | 0 | 26 | 29.7 | 1012 |
| 52 | amount | final-best | `qwen2.5:1.5b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 5 | 88/90 | 1/160 | 0 | 87 | 40.5 | 816 |
| 53 | vendor | final-best | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep2.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 5 | 90/90 | 0/160 | 1 | 90 | 85.8 | 1803 |
| 54 | date | final-best | `qwen2.5:3b` b10 | `column-locks/date.md` (0f1030360a62) | 5 | 109/111 | 0/139 | 0 | 109 | 113.9 | 1414 |
| 55 | category | final-best | `qwen2.5:3b` b1 | `column-locks/category.md` (2afeb8be0344) | 5 | 127/127 | 0/123 | 0 | 127 | 169.5 | 485 |
| 56 | note | final-best | `qwen2.5:3b` b1 | `column-locks/note.md` (e1073a774b36) | 5 | 33/39 | 1/211 | 0 | 32 | 148.3 | 386 |
| 57 | date | j4-small-date-b10 | `qwen2.5:1.5b` b10 | `column-locks/date.md` (0f1030360a62) | 5 | 82/111 | 0/139 | 0 | 82 | 85.8 | 1473 |
| 58 | category | j4-small-cat-b1 | `qwen2.5:1.5b` b1 | `column-locks/category.md` (2afeb8be0344) | 5 | 119/127 | 0/123 | 0 | 119 | 105.6 | 566 |
| 59 | date | j4-small-date-b10 | `qwen2.5-coder:1.5b` b10 | `column-locks/date.md` (0f1030360a62) | 5 | 111/111 | 0/139 | 0 | 111 | 86.1 | 1462 |
| 60 | category | j4-small-cat-b1 | `qwen2.5-coder:1.5b` b1 | `column-locks/category.md` (2afeb8be0344) | 5 | 105/127 | 2/123 | 0 | 103 | 126.0 | 495 |
| 61 | category | j4-small-cat-b1 | `gemma3:1b` b1 | `column-locks/category.md` (2afeb8be0344) | 5 | 19/127 | 0/123 | 1 | 19 | 475.4 | 737 |
| 62 | date | j4-small-date-b10 | `llama3.2:1b` b10 | `column-locks/date.md` (0f1030360a62) | 5 | 0/111 | 0/139 | 90 | 0 | 201.6 | 2298 |
| 63 | category | j4-small-cat-b1 | `llama3.2:1b` b1 | `column-locks/category.md` (2afeb8be0344) | 5 | 63/127 | 21/123 | 0 | 42 | 462.1 | 741 |
| 64 | vendor | j4-3b-keep2-b20 | `qwen2.5:3b` b1 route + keep `qwen2.5:3b` `vendor-keep2.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 5 | 82/90 | 0/160 | 3 | 82 | 105.3 | 1700 |
| 65 | amount | j4-coder-amount-b5 | `qwen2.5-coder:1.5b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 5 | 86/90 | 0/160 | 0 | 86 | 47.2 | 850 |
| 66 | vendor | j4-coder-vendor | `qwen2.5-coder:1.5b` b1 route + keep `qwen2.5-coder:1.5b` `vendor-keep2.md` b20 | `column-locks/vendor.md` (4277e78576c1) | 5 | 82/90 | 0/160 | 0 | 82 | 66.9 | 1808 |
| 67 | note | j4-coder-note-b1 | `qwen2.5-coder:1.5b` b1 | `column-locks/note.md` (e1073a774b36) | 5 | 25/39 | 5/211 | 0 | 20 | 46.2 | 337 |
| 68 | date | r2a-date-b1 | `qwen2.5:3b` b1 | `column-locks/date.md` (0f1030360a62) | 5 | 107/111 | 0/139 | 0 | 107 | 156.6 | 514 |
| 69 | date | r2a-date-b10 | `qwen2.5:3b` b10 | `column-locks/date.md` (0f1030360a62) | 5 | 109/111 | 0/139 | 0 | 109 | 120.2 | 1575 |
| 70 | date | t2-date-b10 | `qwen2.5:3b` b10 | `column-locks/date.md` (0f1030360a62) | 5 | 91/93 | 0/157 | 0 | 91 | 121.5 | 1410 |
| 71 | date | t2-date-b1 | `qwen2.5:3b` b1 | `column-locks/date.md` (0f1030360a62) | 5 | 91/93 | 0/157 | 0 | 91 | 143.2 | 516 |
| 72 | amount | t5-amount-1.5b-b5-base | `qwen2.5:1.5b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 16 | 276/284 | 2/516 | 0 | 274 | 142.4 | 823 |
| 73 | amount | t5-amount-3b-b1 | `qwen2.5:3b` b1 | `column-locks/amount.md` (edb6c2c0612f) | 16 | 283/284 | 0/516 | 0 | 283 | 304.8 | 510 |
| 74 | amount | t5-amount-1.5b-b1 | `qwen2.5:1.5b` b1 | `column-locks/amount.md` (edb6c2c0612f) | 16 | 282/284 | 0/516 | 0 | 282 | 209.1 | 539 |
| 75 | amount | t5-amount-3b-b5 | `qwen2.5:3b` b5 | `column-locks/amount.md` (edb6c2c0612f) | 16 | 257/284 | 20/516 | 0 | 237 | 223.2 | 828 |
| 76 | vendor | t5-vendor-keep-b15-base | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b15 | `column-locks/vendor.md` (4277e78576c1) | 16 | 261/263 | 2/537 | 9 | 259 | 278.0 | 1395 |
| 77 | vendor | t5-vendor-keep-b1 | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b1 | `column-locks/vendor.md` (4277e78576c1) | 16 | 262/263 | 0/537 | 0 | 262 | 445.6 | 549 |
| 78 | vendor | t5-vendor-keep-b5 | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b5 | `column-locks/vendor.md` (4277e78576c1) | 16 | 259/263 | 0/537 | 0 | 259 | 291.1 | 592 |
| 79 | date | t6-date-base | `qwen2.5:3b` b1 | `column-locks/date.md` (0f1030360a62) | 22 | 446/453 | 0/647 | 0 | 446 | 649.4 | 517 |
| 80 | date | t6-date-guard | `qwen2.5:3b` b1 | `lab/date-guard.md` (b43d5fa8f1a9) | 22 | 453/453 | 0/647 | 0 | 453 | 650.7 | 548 |
| 81 | date | t6-date-guard-example | `qwen2.5:3b` b1 | `lab/date-guard-example.md` (8bcd76553b5e) | 22 | 451/453 | 0/647 | 0 | 451 | 645.5 | 581 |
| 82 | date | t8-date-1.5b | `qwen2.5:1.5b` b1 | `column-locks/date-guard.md` (b43d5fa8f1a9) | 22 | 318/453 | 0/647 | 0 | 318 | 396.7 | 770 |
| 83 | category | t8-category-1.5b | `qwen2.5:1.5b` b1 | `column-locks/category.md` (2afeb8be0344) | 22 | 505/540 | 2/560 | 0 | 503 | 471.4 | 732 |
| 84 | note | t8-note-1.5b | `qwen2.5:1.5b` b1 | `column-locks/note.md` (e1073a774b36) | 22 | 117/160 | 4/940 | 0 | 113 | 360.1 | 423 |
| 85 | vendor | t8-vendor-fix-1.5b | `qwen2.5:1.5b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b1 | `column-locks/vendor.md` (4277e78576c1) | 22 | 352/370 | 0/730 | 0 | 352 | 720.0 | 716 |
| 86 | date | t8-date-coder | `qwen2.5-coder:1.5b` b1 | `column-locks/date-guard.md` (b43d5fa8f1a9) | 22 | 453/453 | 0/647 | 0 | 453 | 604.1 | 552 |
| 87 | category | t8-category-3b-base | `qwen2.5:3b` b1 | `column-locks/category.md` (2afeb8be0344) | 22 | 538/540 | 0/560 | 0 | 538 | 741.0 | 489 |
| 88 | note | t8-note-3b-base | `qwen2.5:3b` b1 | `column-locks/note.md` (e1073a774b36) | 22 | 139/160 | 1/940 | 0 | 138 | 663.0 | 390 |
| 89 | vendor | t8-vendor-fix-3b-base | `qwen2.5:3b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b1 | `column-locks/vendor.md` (4277e78576c1) | 22 | 369/370 | 0/730 | 1 | 369 | 543.7 | 547 |
| 90 | category | t9-category-route | route `teams/lab-category-route.yml` (60077fbb5840), stages on `qwen2.5:1.5b` b20 | `column-locks/category-<category>.md` | 22 | 486/540 | 0/560 | 2 | 486 | 151.6 | 1146 |
| 91 | note | t10-note-route | route `teams/lab-note-route.yml` (c6a774264542), stages on `qwen2.5:1.5b` b20 | `column-locks/note-<note>.md` | 22 | 130/160 | 1/940 | 0 | 129 | 226.7 | 1594 |
| 92 | date | t10-date-steps-1.5b | `qwen2.5:1.5b` b1 | `lab/date-steps.md` (48d1753bf9bf) | 22 | 442/453 | 0/647 | 0 | 442 | 527.6 | 796 |
| 93 | vendor | t10-vendor-steps-1.5b | `qwen2.5:1.5b` b1 route + keep `qwen2.5:1.5b` `vendor-keep.md` b1 | `lab/vendor-steps.md` (6ede8c5f9c72) | 22 | 361/370 | 0/730 | 1 | 361 | 418.8 | 609 |
| 94 | category | t11-category-route-list | route `teams/lab-category-route-list.yml` (420ba1a06843), stages on `qwen2.5:1.5b` b20 | `lab/category-<category>-list.md` | 22 | 485/540 | 0/560 | 1 | 485 | 154.2 | 1202 |
| 95 | note | t11-note-route-list | route `teams/lab-note-route-list.yml` (35cca52252c8), stages on `qwen2.5:1.5b` b20 | `lab/note-<note>-list.md` | 22 | 129/160 | 1/940 | 0 | 128 | 158.2 | 1606 |
| 96 | category | t11-category-route-was | route `teams/lab-category-route-was.yml` (01f5838f608a), stages on `qwen2.5:1.5b` b20 | `lab/category-<category>-was.md` | 22 | 528/540 | 1/560 | 4 | 527 | 207.8 | 1345 |
| 97 | note | t11-note-route-was | route `teams/lab-note-route-was.yml` (c40e9eaedf5c), stages on `qwen2.5:1.5b` b20 | `lab/note-<note>-was.md` | 22 | 134/160 | 1/940 | 0 | 133 | 236.1 | 1770 |
| 98 | category | t12-category-route-3b | route `teams/lab-category-route-3b.yml` (49a9c1c08b07), stages on `qwen2.5:3b` b20 | `column-locks/category-<category>.md` | 22 | 441/540 | 0/560 | 10 | 441 | 269.9 | 1144 |
| 99 | note | t12-note-route-3b | route `teams/lab-note-route-3b.yml` (584b31446304), stages on `qwen2.5:3b` b20 | `column-locks/note-<note>.md` | 22 | 116/160 | 3/940 | 6 | 113 | 245.5 | 1610 |
| 100 | category | t13-category-route-was-b1 | route `teams/lab-category-route-was-b1.yml` (d5e67cad7c35), stages on `qwen2.5:1.5b` b1 | `lab/category-<category>-was.md` | 22 | 490/540 | 0/560 | 0 | 490 | 469.7 | 487 |
| 101 | note | t13-note-route-was-b1 | route `teams/lab-note-route-was-b1.yml` (5641c8c9ba04), stages on `qwen2.5:1.5b` b1 | `lab/note-<note>-was.md` | 22 | 132/160 | 0/940 | 0 | 132 | 515.1 | 441 |
| 102 | vendor | t15-vendor-keep-3b | `qwen2.5:3b` b1 route + keep `qwen2.5:3b` `vendor-keep.md` b1 | `column-locks/vendor.md` (4277e78576c1) | 22 | 368/370 | 0/730 | 0 | 368 | 740.5 | 478 |
| 103 | vendor | t16-vendor-fix-all-3b | `qwen2.5:3b` b1, every row (no route) | `column-locks/vendor.md` (4277e78576c1) | 22 | 368/370 | 1/730 | 1 | 367 | 842.3 | 478 |
