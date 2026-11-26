# Ablation

Which stages of the column-locks v2 team (`teams/column-locks.yml`, same stages as `team.yml`) earn their place. Each ablation removes
one stage (or one stage and the route that feeds it) and leaves every other line of the file as it is. The ablated files are
`teams/ablate-*.yml`; their cards are in [cards/](cards/) as `ablate-<name>-<seed>.*`, and every run is also a row in
[EXPERIMENTS.md](EXPERIMENTS.md).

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
