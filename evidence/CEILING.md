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
| `column-locks-v6-12345` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 21.0 % |
| `column-locks-v6-12345-r2` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 19.8 % |
| `column-locks-v6-12345-r3` | 12345 | 81 | 0 | 100.0 % | 100.0 % | 81 of 81 | 0 | 18.5 % |
| `column-locks-v6-139109` | 139109 | 78 | 1 | 98.7 % | 98.7 % | 77 of 77 | 0 | 57.7 % |
| `column-locks-v6-946521` | 946521 | 100 | 2 | 98.0 % | 98.0 % | 98 of 98 | 0 | 64.0 % |
| `column-locks-v6-530926` | 530926 | 96 | 1 | 99.0 % | 97.9 % | 95 of 95 | 1 | 42.7 % |
| `column-locks-v6-248155` | 248155 | 91 | 0 | 100.0 % | 97.8 % | 89 of 91 | 0 | 59.3 % |
| `column-locks-v6-573080` | 573080 | 80 | 1 | 98.8 % | 98.8 % | 79 of 79 | 0 | 63.7 % |
| `rehearsal-247739` | 247739 | 89 | 2 | 97.8 % | 97.8 % | 87 of 87 | 0 | 44.9 % |

Over the 9 runs: 777 dirty cells, 7 of them blanked notes. The team fixed 768 of the 770 cells that can be fixed (99.7 %) and
broke 1 clean cell. The best net repair any team could reach on these nine files averages 99.1 %; the team's mean is 98.78 %. The
stock team fixed 455 and broke 112 on the same files. On four of the seven seeds (12345, 946521, 573080 and the rehearsal seed
247739) the team reached the best possible net repair.

The `note` column of the final team reads 80.0 % to 100 % on the cards. Every note it missed in these runs was a blanked one: on
the notes that can be known it is 100 %.

## Where the team still loses cells

From the cleaned files of the nine runs, three cells in all:

- `date` (`qwen2.5:3b`, one row per request, format guard): `12 Sep 2026` read as December 9 (248155).
- `amount` (`qwen2.5:1.5b`, one row per request): on a swapped row the amount came from the category column as `$ 89.17` and kept
  its currency sign (248155).
- `category` (`qwen2.5:3b`, one row per request): a clean `dining` changed to `entertainment` for Noodle House (530926).

The three runs on seed 12345 and the rehearsal lost nothing that could be recovered.

## The files before

Each step removed a kind of loss the step before still had, measured on seeds neither file had seen
([EXPERIMENTS.md](EXPERIMENTS.md), Deviations, 2026-12-02):

- `afb649d56e1e` lost most in `amount` (the prompt's example values copied as answers, a currency sign kept, a cent changed) and
  `vendor-keep` (a neighbouring row's vendor copied, which also cost the category). Both moved to one row per request: cells lost
  went from 11 to 4 on five unseen seeds.
- `45997c765a7b` still left day-first dates written day-month-year, and two of its runs kept duplicate rows when both sweeps left
  the same ids unread (its rehearsal on 919241 and seed 139109). The date format guard and the every-row sweep took the next five
  unseen seeds from 4 cells lost to 3, from 39 unread sweep rows to 10 and from two kept duplicates to none.
