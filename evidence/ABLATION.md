# Ablation

Which stages of the column-locks v2 team (`teams/column-locks.yml`, same stages as `team.yml`) earn their place. Each ablation removes
one stage (or one stage and the route that feeds it) and leaves every other line of the file as it is. The ablated files are
`teams/ablate-*.yml`; their cards are in [cards/](cards/) as `ablate-<name>-<seed>.*`, and every run is also a row in
[EXPERIMENTS.md](EXPERIMENTS.md).

The ablations were run with the `date` stage at batch 10. Since 2026-12-02 `team.yml` runs that stage at batch 1 (EXPERIMENTS.md,
Deviations); the ablations were not repeated with it.

## Method (written before the first ablation run)

- Seeds: three tuning seeds, 886617, 961767 and 10972, one run each, 50 rows, same laptop as every other run. The full team's numbers
  on these seeds are its tuning cards `column-locks-v2-<seed>`.
- Compared on the team's own net repair (not delta), because the stock team's score on the same seed moves by up to 11.5 points
  between runs.
- A stage stays if removing it lowers the mean net repair by at least 1.0 point, or, for the junk and duplicate stages, if removing it
  leaves a junk row or a duplicate on any of the three seeds. Otherwise it is removed from the team and the reason is written below.

| Ablation | Removed | File |
|---|---|---|
| no-junk-again | `junk-split-again` + `junk-again` (second junk pass) | `teams/ablate-no-junk-again.yml` |
| no-sweep | `sweep` (first duplicate sweep, batch 15) | `teams/ablate-no-sweep.yml` |
| no-sweep-again | `sweep-again` (second duplicate sweep, batch 12) | `teams/ablate-no-sweep-again.yml` |
| no-amount | `amount` | `teams/ablate-no-amount.yml` |
| no-vendor-split | `vendor-split` + `vendor-keep`: every row goes to `vendor-fix` (3b, batch 1) | `teams/ablate-no-vendor-split.yml` |
| no-vendor-fix | `vendor-fix`: vendors that are not one of the 31 names pass through untouched | `teams/ablate-no-vendor-fix.yml` |
| no-category | `category` | `teams/ablate-no-category.yml` |
| no-date | `date` | `teams/ablate-no-date.yml` |
| no-note | `note` | `teams/ablate-no-note.yml` |

## Results

27 fights on 2026-11-26, 00:53 to 02:26 UTC, all with the ablation files at commit `ac921f8`; every one finished with 0 failed
requests, 0 real rows dropped and 0 junk rows kept, and its largest request was 1,412 tokens. Means over the three seeds; the full
team row is the three tuning cards `column-locks-v2-<seed>`.

| Team | Net repair per seed | Mean net repair | Change | Mean delta | Dup kept (runs) | Mean broken | Mean seconds |
|---|---|---|---|---|---|---|---|
| full team (v2) | 96.6, 96.7, 97.8 | 97.03 % | | +40.6 | 0 | 0.33 | 136.3 |
| no-junk-again | 96.6, 96.7, 97.8 | 97.03 % | 0.00 | +39.7 | 0 | 0.67 | 136.3 |
| no-sweep | 96.6, 96.7, 97.8 | 97.03 % | 0.00 | +40.5 | 0 | 0.67 | 132.3 |
| no-sweep-again | 94.3, 95.6, 97.8 | 95.90 % | −1.13 | +45.8 | 1 (886617) | 0.67 | 132.6 |
| no-amount | 75.9, 80.0, 78.3 | 78.07 % | −18.97 | +21.2 | 0 | 0.00 | 128.0 |
| no-vendor-split | 96.6, 96.7, 97.8 | 97.03 % | 0.00 | +36.4 | 0 | 0.67 | 161.9 |
| no-vendor-fix | 78.2, 82.2, 76.1 | 78.83 % | −18.20 | +16.9 | 0 | 0.67 | 124.1 |
| no-category | 70.1, 70.0, 66.3 | 68.80 % | −28.23 | +16.0 | 0 | 1.00 | 98.7 |
| no-date | 67.8, 71.1, 71.7 | 70.20 % | −26.83 | +13.2 | 1 (886617) | 0.67 | 112.3 |
| no-note | 87.4, 88.9, 93.5 | 89.93 % | −7.10 | +28.7 | 1 (886617) | 0.33 | 102.2 |

Mean delta moves with the stock team's score on each run (its net repair on these three seeds ranged from 43.3 % to 67.8 % in these
27 fights), which is why the change in the team's own net repair decides. Per column (referee's `per_column_repair_pct`, mean over
three seeds): without `amount` the amount column falls from 98.1 % to 0 %; without `vendor-fix` vendor falls from 97.6 % to 12.0 %;
without `category`, `date` or `note` that column falls to 0 %. No other stage repairs that column.

## What each stage is worth

- **The five column stages** (`amount`, `vendor-fix`, `category`, `date`, `note`) each carry 7 to 28 points of net repair. All stay.
- **`sweep-again`** stays on both counts: removing it lowered net repair by 1.13 points and left a duplicate on 886617.
- **`vendor-split` + `vendor-keep`** add no net repair (the same 97.03 %), but without them every vendor goes through the 3b
  fixer one row at a time: about 33 more requests per fight and 25.7 seconds slower (+18.8 %). They stay for speed.
- **`sweep`** and **`junk-split-again` + `junk-again`** change nothing on these three seeds. `junk-again` received 0 rows in every
  v2 fight so far (ten fights), so it sends no request and costs no time. Removing `sweep` saved 3.9 seconds (2.9 %). Both stay; the
  reason is under Decision.

## Decision

The rule above, read alone, would remove `sweep` and the second junk pass. They stay, for two reasons, both written down before
the team changes:

1. The tuning rule in [EXPERIMENTS.md](EXPERIMENTS.md), written before the first fight, accepts a change to the team only if net
   repair rises by 1.0 point, or stays within 0.5 points while seconds fall by at least 10 % or the weights fall. Removing a stage is
   such a change. Removing `sweep` saves 2.9 % and removing the second junk pass saves nothing, so neither removal passes it.
2. The duplicate guard is thinner than it looked. Seven of these ablation runs on 886617 kept both sweeps, and two of them
   (no-date and no-note) still kept one duplicate: in those runs the first sweep could not read 17 and 14 of its 60 rows and the
   second 7 and 4 of 51, and one pair fell in the unread rows of both. Before J6, ten v2 fights had kept no duplicate. Dropping one
   of the two sweeps makes that more likely, not less.

So `teams/column-locks.yml` and `team.yml` are unchanged (sha `b9e30f6c4bf1`). Point 2 is a weakness of the submitted team, and it
is the next thing to fix before the held-out runs: make the sweep replies readable, and measure the fix on 886617 first.
