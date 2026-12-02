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
| `column-locks-v4-12345` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 19.8 % |
| `column-locks-v4-12345-r2` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 21.0 % |
| `column-locks-v4-12345-r3` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 18.5 % |
| `column-locks-v4-148717` | 148717 | 95 | 1 | 98.9 % | 96.8 % | 92 of 94 | 0 | 54.7 % |
| `column-locks-v4-946618` | 946618 | 85 | 1 | 98.8 % | 97.6 % | 83 of 84 | 0 | 48.2 % |
| `column-locks-v4-261301` | 261301 | 85 | 0 | 100.0 % | 100.0 % | 85 of 85 | 0 | 62.4 % |
| `column-locks-v4-156124` | 156124 | 94 | 0 | 100.0 % | 96.8 % | 93 of 94 | 2 | 41.5 % |
| `column-locks-v4-244962` | 244962 | 74 | 3 | 95.9 % | 94.6 % | 71 of 71 | 1 | 48.6 % |
| `rehearsal` | 202544 | 85 | 2 | 97.6 % | 92.9 % | 82 of 83 | 3 | 49.4 % |

Over the 9 runs: 761 dirty cells, 7 of them blanked notes. The team fixed 749 of the 754 cells that can be fixed (99.3 %) and
broke 6 clean cells. The best net repair any team could reach on these nine files averages 99.0 %; the team's mean is 97.63 %.
The stock team fixed 460 and broke 149 on the same files.

The `note` column of the final team reads 70.0 % to 100 % on the cards. Every note it missed in these runs was a blanked one:
on the notes that can be known it is 100 %.

## Where the team still loses cells

From the cleaned files of the eight laptop runs (the rehearsal ran in a temporary clone that was not kept, so its 3 broken cells
and 1 missed date are not broken down here):

- `amount` (`qwen2.5:1.5b`, five rows per request): 3 amounts left wrong and 1 clean amount changed. Two of the wrong answers
  are example values from the amount prompt copied as answers, the problem the column lab already measured (LAB.md, finding 5);
  one is a swapped row where the currency sign was kept; the clean one was rounded by one cent.
- `vendor-keep` (`qwen2.5:1.5b`, fifteen rows per request): one clean vendor replaced by a neighbouring row's vendor. The
  category stage then looked up the wrong vendor, so the same row cost a second clean cell.
- `date` (`qwen2.5:3b`, one row per request): one date written day-month-year instead of year-month-day.

Everything else in those eight runs was right: no duplicate or junk row kept, no real row dropped, no failed request.
