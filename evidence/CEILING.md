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
| `column-locks-v6-705397` | 705397 | 98 | 1 | 99.0 % | 99.0 % | 97 of 97 | 0 | 50.0 % |
| `column-locks-v6-673575` | 673575 | 85 | 2 | 97.6 % | 97.6 % | 83 of 83 | 0 | 43.5 % |
| `column-locks-v6-597492` | 597492 | 100 | 0 | 100.0 % | 100.0 % | 100 of 100 | 0 | 51.0 % |
| `column-locks-v6-888083` | 888083 | 88 | 1 | 98.9 % | 98.9 % | 87 of 87 | 0 | 40.9 % |
| `column-locks-v6-141893` | 141893 | 94 | 1 | 98.9 % | 98.9 % | 93 of 93 | 0 | 37.2 % |
| `column-locks-v6-496649` | 496649 | 101 | 2 | 98.0 % | 98.0 % | 99 of 99 | 0 | 57.4 % |
| `column-locks-v6-182484` | 182484 | 87 | 3 | 96.6 % | 96.6 % | 84 of 84 | 0 | 50.6 % |
| `column-locks-v6-365634` | 365634 | 91 | 2 | 97.8 % | 97.8 % | 89 of 89 | 0 | 59.3 % |
| `column-locks-v6-210128` | 210128 | 87 | 0 | 100.0 % | 100.0 % | 87 of 87 | 0 | 69.0 % |
| `column-locks-v6-292320` | 292320 | 93 | 3 | 96.8 % | 96.8 % | 90 of 90 | 0 | 58.1 % |
| `column-locks-v6-16771` | 16771 | 89 | 1 | 98.9 % | 98.9 % | 88 of 88 | 0 | 40.4 % |
| `column-locks-v6-1491` | 1491 | 93 | 1 | 98.9 % | 98.9 % | 92 of 92 | 0 | 55.9 % |
| `column-locks-v6-4419` | 4419 | 106 | 3 | 97.2 % | 97.2 % | 103 of 103 | 0 | 71.7 % |
| `column-locks-v6-8063` | 8063 | 121 | 2 | 98.3 % | 98.3 % | 119 of 119 | 0 | 37.2 % |
| `column-locks-v6-18698` | 18698 | 90 | 3 | 96.7 % | 94.4 % | 86 of 87 | 1 | 51.1 % |
| `rehearsal-247739` | 247739 | 89 | 2 | 97.8 % | 97.8 % | 87 of 87 | 0 | 44.9 % |

Over the 24 runs: 2,200 dirty cells, 32 of them blanked notes. The team fixed 2,165 of the 2,168 cells that can be fixed (99.9 %)
and broke 2 clean cells. The best net repair any team could reach on these files averages 98.6 %; the team's mean is 98.35 %. The
stock team fixed 1,292 and broke 216 on the same files. On 21 of the 24 files the team reached the best possible net repair,
including all ten held-out seeds drawn after the file was final (909 of 909 recoverable cells, none broken) and four of the five
stress seeds.

The `note` column of the final team never misses a note that can be known: every note it missed in these runs was a blanked one.

## Where the team still loses cells

From the cleaned files of the 24 runs, five cells in all, of three kinds:

- `amount` (`qwen2.5:1.5b`, one row per request), on a row where the generator swapped the amount and the category: the amount was
  taken from the category column but kept its currency sign (`$ 89.17` on 248155, `$1523.07` on 18698). Twice.
- `category` (`qwen2.5:3b`, one row per request): a clean `dining` changed to `entertainment` for a diner (Noodle House on 530926,
  Sunrise Diner on 18698). Twice, the only clean cells the team broke.
- `date` (`qwen2.5:3b`, one row per request, format guard): `12 Sep 2026` read as December 9 (248155). Once.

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
