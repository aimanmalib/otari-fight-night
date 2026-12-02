# Submission

Entry for the **Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1** (Fight Night). Team: `team.yml` (sha256 `afb649d56e1e`)
with its prompts in [prompts/column-locks/](prompts/column-locks/). Every number below comes from
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), where every recorded run is listed.

## 1. Fight card

Seed 12345 is the seed the kit's AGENTS.md uses for the run before submitting. The stock team keeps three junk rows on that file,
so every team's delta is large there. Read the mean and the lowest next to it.

+81.5 is the highest delta of the 9 recorded 50-row runs of the final `team.yml` on 7 seeds, all with Ollama on the laptop GPU.
Over all 9 the mean delta is **+57.2** and the lowest is **+37.6** (seed 261301, where the stock team itself reached 62.4 %). Three
of the 9 runs are on seed 12345 (+80.2, +79.0, +81.5), which lifts that mean: on the five held-out seeds alone the mean delta is
+46.1. The team kept no duplicate or junk row, dropped no real row and had no failed request in any of the 9. The card was picked
by the rule written down before the first run of this file: its run with the highest delta ([evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md),
Deviations, 2026-12-02).

Card files: [fight-card.json](fight-card.json) and [fight-card.md](fight-card.md) at the repo root, as the organizers asked on Discord. The same run is kept as [evidence/cards/final.json](evidence/cards/final.json) with its [request log](evidence/cards/final.log.jsonl) and [terminal output](evidence/cards/column-locks-v4-12345-r3.terminal.txt). Check it with `make check-card CARD=fight-card.json`.

````markdown
# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+81.5 points**: net repair 100.0% vs 18.5% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T04:44:10+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 6.18.33.2-microsoft-standard-WSL2 (x86_64)
- CPU: Intel(R) Core(TM) i7-10870H CPU @ 2.20GHz
- RAM: 12 GB
- GPU: NVIDIA GeForce RTX 3060 Laptop GPU (6144 MiB)
- Ollama 0.40.18, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 18.5% | **100.0%** (+81.5) |
| Problems fixed | 42 / 81 | 81 / 81 |
| Clean cells broken | 27 | 0 |
| Cells exactly right (reference) | 75.1% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 93 |
| Request seconds (including failures) | 72.3 | 142.6 |
| Requests | 12 | 191 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 9.6 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 17.6%, amount 84.6%, category 50.0%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 191 |
| Errors | 0 | 0 |
| Prompt tokens | 17572 | 82599 |
| Completion tokens | 6554 | 12542 |
| Avg gateway latency (ms) | 5990 | 712 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.7 | 2 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.6 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 34 | 4.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.4 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 31.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 401 | 1.0% | 3.2% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3968 | 833 | 5.0% | 4.4% | ollama: 4 |
| sweep-again | 3886 | 730 | 4.9% | 4.0% | ollama: 5 |
| amount | 6981 | 1057 | 8.4% | 6.0% | ollama: 10 |
| vendor-keep | 2422 | 643 | 3.2% | 3.3% | ollama: 3 |
| vendor-fix | 6312 | 1101 | 7.8% | 9.5% | ollama: 16 |
| category | 20515 | 2820 | 24.5% | 24.8% | ollama: 50 |
| date | 22809 | 2477 | 26.6% | 22.5% | ollama: 50 |
| note | 15176 | 2480 | 18.6% | 22.3% | ollama: 50 |

Most request time: **category** (24.8%). Most tokens: **date** (26.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
````

The large delta comes from the stock team as much as from mine: on this file the stock team kept three junk rows and broke 27
clean cells, and scored 18.5 %. Over the four 50-row runs of seed 12345 recorded here (three with this file, one with the earlier
file) the stock team scored 18.5 % to 22.2 %; on seed 886617 it scored 51.7 % to 64.4 % over 21 runs. Read every delta against
that spread. My team repaired all 81 dirty cells of this file in each of the three runs of the final file.

### Every seed the final team ran

The final `team.yml` differs from the file behind the 27 runs in the second table by one number: the `date` stage now sends one row per request instead of ten. On five seeds that neither file had seen, run once each with both files, mean net repair went from 94.50 % to 97.16 %. The rule for that comparison was written down before the first run of the new file ([evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), Deviations).

All 50 rows, preset `medium`, the same laptop, Ollama on the GPU. Broken = clean cells broken. No run in either table had a kept
duplicate, a kept junk row, a dropped real row or a failed request, so those columns are left out here; they are in the Runs table
of [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), with the card and request log of each run in
[evidence/cards/](evidence/cards/).

The final `team.yml` (`afb649d56e1e`), 9 runs on 7 seeds:

| Seed | Set | Net repair team / stock | Delta | Broken team / stock | Card |
|---|---|---|---|---|---|
| 12345 | the kit's seed | 100.0 % / 19.8 % | +80.2 | 0 / 26 | `column-locks-v4-12345` |
| 12345 | the kit's seed, second run | 100.0 % / 21.0 % | +79.0 | 0 / 26 | `column-locks-v4-12345-r2` |
| 12345 | the kit's seed, third run | 100.0 % / 18.5 % | **+81.5** | 0 / 27 | `final` (copy of `column-locks-v4-12345-r3`) |
| 148717 | held-out | 96.8 % / 54.7 % | +42.1 | 0 / 11 | `column-locks-v4-148717` |
| 946618 | held-out | 97.6 % / 48.2 % | +49.4 | 0 / 17 | `column-locks-v4-946618` |
| 261301 | held-out | 100.0 % / 62.4 % | +37.6 | 0 / 4 | `column-locks-v4-261301` |
| 156124 | held-out | 96.8 % / 41.5 % | +55.3 | 2 / 14 | `second` (copy of `column-locks-v4-156124`) |
| 244962 | held-out | 94.6 % / 48.6 % | +46.0 | 1 / 14 | `column-locks-v4-244962` |
| 202544 | new seed, fresh clone of the kit | 92.9 % / 49.4 % | +43.5 | 3 / 10 | `rehearsal` |

Mean net repair 97.63 % (lowest 92.9 %) against a stock mean of 40.46 % (18.5 % to 62.4 %). Across the 9 runs the team broke 6 clean
cells and the stock team 149. The second card, [evidence/cards/second.json](evidence/cards/second.json), is the best held-out run
of this file.

Not every dirty cell can be repaired: the generator blanks a few notes, and a note does not follow from any other column.
[evidence/ceiling.py](evidence/ceiling.py) rebuilds each of these files with the kit's generator, checks its sha against the card
and counts them: 7 of the 761 dirty cells in these 9 runs. The team fixed 749 of the other 754 (99.3 %); the best net repair any
team could reach on these files averages 99.0 %. The per-run table, and the stages where the team still loses cells, are in
[evidence/CEILING.md](evidence/CEILING.md).

The file before the change (`b9e30f6c4bf1`, kept as `teams/column-locks.yml`, `date` at ten rows per request), 27 runs on 22 seeds:

| Seed | Set | Net repair team / stock | Delta | Broken team / stock | Card |
|---|---|---|---|---|---|
| 886617 | tuning | 96.6 % / 56.3 % | +40.3 | 0 / 15 | `column-locks-v2-886617` |
| 886617 | tuning, second run | 97.7 % / 54.0 % | +43.7 | 0 / 17 | `column-locks-v2-886617-r2` |
| 961767 | tuning | 96.7 % / 50.0 % | +46.7 | 1 / 11 | `column-locks-v2-961767` |
| 961767 | tuning, second run | 95.6 % / 40.0 % | +55.6 | 2 / 18 | `column-locks-v2-961767-r2` |
| 10972 | tuning | 97.8 % / 63.0 % | +34.8 | 0 / 4 | `column-locks-v2-10972` |
| 10972 | tuning, second run | 97.8 % / 57.6 % | +40.2 | 0 / 3 | `column-locks-v2-10972-r2` |
| 331356 | tuning | 99.0 % / 69.0 % | +30.0 | 0 / 3 | `column-locks-v2-331356` |
| 331356 | tuning, second run | 100.0 % / 70.0 % | +30.0 | 0 / 2 | `column-locks-v2-331356-r2` |
| 475653 | tuning | 95.5 % / 36.4 % | +59.1 | 0 / 8 | `column-locks-v2-475653` |
| 475653 | tuning, second run | 95.5 % / 44.3 % | +51.2 | 0 / 0 | `column-locks-v2-475653-r2` |
| 16771 | stress: many junk rows | 97.8 % / 62.9 % | +34.9 | 1 / 5 | `column-locks-v2-16771` |
| 1491 | stress: many duplicates | 96.8 % / 53.8 % | +43.0 | 0 / 1 | `column-locks-v2-1491` |
| 4419 | stress: swapped rows | 97.2 % / 73.6 % | +23.6 | 0 / 1 | `column-locks-v2-4419` |
| 8063 | stress: many problems | 97.5 % / 43.8 % | +53.7 | 1 / 13 | `column-locks-v2-8063` |
| 18698 | stress: many rows | 95.6 % / 46.7 % | +48.9 | 1 / 15 | `column-locks-v2-18698` |
| 588998 | held-out | 92.0 % / 46.0 % | +46.0 | 0 / 6 | `column-locks-v2-588998` |
| 257837 | held-out | 93.7 % / 54.7 % | +39.0 | 0 / 0 | `column-locks-v2-257837` |
| 988644 | held-out | 94.0 % / 57.8 % | +36.2 | 0 / 5 | `column-locks-v2-988644` |
| 39782 | held-out | 98.7 % / 54.4 % | +44.3 | 0 / 5 | `column-locks-v2-39782` |
| 547456 | held-out | 98.9 % / 55.4 % | +43.5 | 0 / 8 | `column-locks-v2-547456` |
| 483325 | new seed, fresh clone of the kit | 97.7 % / 51.1 % | +46.6 | 0 / 3 | `rehearsal-483325` |
| 12345 | the kit's seed | 93.8 % / 22.2 % | **+71.6** | 0 / 23 | `column-locks-v2-12345` |
| 148717 | new held-out, paired with the final file | 95.8 % / 58.9 % | +36.9 | 0 / 5 | `column-locks-v2-148717` |
| 946618 | new held-out, paired with the final file | 95.3 % / 49.4 % | +45.9 | 0 / 13 | `column-locks-v2-946618` |
| 261301 | new held-out, paired with the final file | 94.1 % / 62.4 % | +31.7 | 0 / 2 | `column-locks-v2-261301` |
| 156124 | new held-out, paired with the final file | 96.8 % / 39.4 % | +57.4 | 2 / 16 | `column-locks-v2-156124` |
| 244962 | new held-out, paired with the final file | 90.5 % / 43.2 % | +47.3 | 1 / 13 | `column-locks-v2-244962` |

Mean net repair 96.24 % (lowest 90.5 %) against a stock mean of 52.46 % (22.2 % to 73.6 %); mean delta +43.8, lowest +23.6, highest
+71.6. Across the 27 runs that file broke 9 clean cells and the stock team 215. On two of the five paired seeds the earlier file's
delta was the higher one (156124 and 244962), because the stock team scored lower in its run.

## 2. Team

I split the job by column because a 3B model that rewrites whole rows also breaks cells nobody asked it to touch. In the 36 runs
of both files the stock team broke 364 clean cells and my team broke 15. Each column has its own single-voter `vote` stage, and the referee takes only
that column from the reply. Junk and duplicates are decided by code: a `route` on `id` finds the rows with no id, and two sweep
stages mark every row `drop`, so the referee keeps one copy of each id. The stage that made the difference is `category`. Without it
net repair fell from 97.03 % to 68.80 % on three seeds ([evidence/ABLATION.md](evidence/ABLATION.md)).

### Details

Junk and duplicates go first, and code does the deciding. A `route` on `id` sends only rows with no id to the junk stage. Two `sweep`
stages, with batches of 15 and 12, mark every row `drop`, and the referee keeps exactly one copy of each id. That is why one card row
looks alarming: "Real rows a model tried to delete (refused)" is higher for this team than for the stock team (93 against 43 on the headline card), on
purpose. The referee refuses every delete after the first copy, so the duplicate copies go and every real row stays. The rows to read
are "Duplicates kept" and "Real rows dropped": 0 and 0 in each of the 36 GPU runs of this team, both files. One extra run with Ollama on the
CPU only kept one duplicate, because the first sweep could not read 24 of its 60 rows (`cpu-only-886617` in
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md)).

Then single-voter `vote` stages each own one column. The referee takes only that column from the reply, so a model cannot damage the
other four. Vendor has two: a `route` sends names that are already one of the kit's vendors to a stage that may only trim spaces,
and the rest to a 3B fixer. Amounts go to `qwen2.5:1.5b`; dates, categories and notes to `qwen2.5:3b`. Every column stage sees
one row per request: with several rows in one request a model copies a value from a neighbouring row (the amount prompt's example
values turned up as answers at five rows, and the keep stage gave one row its neighbour's vendor at fifteen;
[evidence/LAB.md](evidence/LAB.md), seventh round). For the date stage the reason was different: with ten rows per request it repaired 95.7 to 100 % of dates on the seeds I tuned on but only 75 to 100 % on the five held-out seeds.
Batch sizes keep every request under 3,300 tokens (the largest in any run of this team was 2,543), because Ollama's default context is
4,096 tokens and a longer request is cut without an error: the limit was read with `ollama ps` (Deviations, 2026-11-25, in
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md#pre-registration)), and the one fight that went over it is kept apart in
[evidence/over-limit/](evidence/over-limit/).

The stage that made the difference was `category`. Without it net repair fell from 97.03 % to 68.80 % on the three tuning seeds
([evidence/ABLATION.md](evidence/ABLATION.md); the ablations were run with the date stage at ten rows per request). Every column stage carries 7 to 28 points. No stage was removed: the first `sweep`
and the second junk pass changed nothing on those seeds, but removing them gains no net repair and saves under 3 % of the time, which
the tuning rule written before the first fight does not accept, and two sweeps are the duplicate guard. Two ablation runs that kept
both sweeps still kept one duplicate when the sweep replies could not be read; a third prompt that made them more readable was
measured and rejected under the same rule (+0.35 points over ten runs).

## 3. Feedback (the friction log)

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

[OWNER WRITES THIS SECTION]

**What did you look for in Otari (dashboard, logs, config) and not find?**

[OWNER WRITES THIS SECTION]

**Would you put Otari in front of your own local models after this? Why or why not?**

[OWNER WRITES THIS SECTION]

## 4. Video

Screen recording, up to 3 minutes, with my own voice: `make fight` running, the fight card, and what I changed in `team.yml` and why.

[OWNER: video link]
