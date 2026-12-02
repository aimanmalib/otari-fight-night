# What no team can repair

Net repair divides by every dirty cell, but not every dirty cell can be repaired. The generator's `blank` step empties a note
or a category. A blanked category comes back from the vendor (the vendor decides the category), but a note is not derived from
any other column: once it is empty, no team can know what it was. So on some files the best possible net repair is below 100 %,
and a team's note column looks weak there even when it fixed every note that could be fixed.

[`ceiling.py`](ceiling.py) counts those cells for each recorded fight. It rebuilds the seed's golden and messy files with the
kit's own public generator (the same calls as `fightnight/referee.make_dataset`), checks that the messy file's sha256 is the one
printed on the card and that the dirty-cell count matches the card, and reads nothing else: no `data/` folder and no golden file
written by a fight. Rerun it from the repository root:

```
uv run python evidence/ceiling.py
```

## The final team's runs

| Card | Seed | Dirty cells | Cannot be recovered | Best possible net repair | Team net repair | Team: recoverable cells fixed | Team: clean cells broken | Stock net repair |
|---|---|---|---|---|---|---|---|---|
| `column-locks-v5-12345` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 19.8 % |
| `column-locks-v5-12345-r2` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 22.2 % |
| `column-locks-v5-12345-r3` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 18.5 % |
| `column-locks-v5-175734` | 175734 | 83 | 2 | 97.6 % | 96.4 % | 80 of 81 | 0 | 50.6 % |
| `column-locks-v5-639674` | 639674 | 91 | 2 | 97.8 % | 97.8 % | 89 of 89 | 0 | 69.2 % |
| `column-locks-v5-325751` | 325751 | 85 | 2 | 97.6 % | 96.5 % | 83 of 83 | 1 | 42.4 % |
| `column-locks-v5-12276` | 12276 | 78 | 0 | 100.0 % | 97.4 % | 76 of 78 | 0 | 38.5 % |
| `column-locks-v5-765637` | 765637 | 84 | 1 | 98.8 % | 98.8 % | 83 of 83 | 0 | 53.6 % |
| `rehearsal-919241` | 919241 | 88 | 0 | 100.0 % | 96.6 % | 85 of 88 | 0 | 55.7 % |

Over the 9 runs: 752 dirty cells, 7 of them blanked notes. The team fixed 739 of the 745 cells that can be fixed (99.2 %) and
broke 1 clean cell. The best net repair any team could reach on these nine files averages 99.1 %; the team's mean is 98.17 %. The
stock team fixed 456 and broke 142 on the same files. On seeds 639674 and 765637 the team reached the best possible net repair.

The `note` column of the final team reads 50.0 % to 100 % on the cards. Every note it missed in these runs was a blanked one or was
in the one duplicated row of the rehearsal: on the notes that can be known it is 100 %.

## Where the team still loses cells

From the cleaned files of the nine runs (the rehearsal's from its fresh clone on the laptop):

- `date` (`qwen2.5:3b`, one row per request): three day-first dates (`28/10/2026`, `19/9/2026`, `28/12/2026`) written
  day-month-year with dashes instead of year-month-day, one each on 175734, 12276 and the rehearsal.
- `amount` (`qwen2.5:1.5b`, one row per request): one clean amount moved by a cent (325751).
- `category` (`qwen2.5:3b`, one row per request): one blanked category filled with the wrong value (12276).
- Duplicates: in the rehearsal both sweeps left one id unread, so a duplicate copy stayed and that row's two dirty cells scored
  nothing.

The three runs on seed 12345 lost nothing.

## The previous file

The previous file (`afb649d56e1e`, `amount` at five rows per request and `vendor-keep` at fifteen) fixed 749 of the 754
recoverable cells in its own nine runs and broke 6 clean cells. Most of what it lost was in those two stages: the amount prompt's
example values copied as answers, a currency sign kept on a swapped row, an amount rounded by a cent, and one clean vendor replaced
by a neighbouring row's (which also cost that row's category). Both stages now send one row per request; on five seeds neither file
had seen, cells lost went from 11 to 4 ([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02; [LAB.md](LAB.md), seventh
round).
