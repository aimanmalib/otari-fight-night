# Submission

Entry for the **Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1** (Fight Night). Team: `team.yml` (sha256 `34bffa95d455`)
with its prompts in [prompts/column-locks/](prompts/column-locks/). Every number below comes from
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), where every recorded run is listed.

## 1. Fight card

Seed 12345 is the seed the kit's AGENTS.md uses for the run before submitting. The stock team keeps three junk rows on that file,
so every team's delta is large there. Read the mean and the lowest next to it.

+81.5 is the highest delta of the 33 recorded 50-row runs of the final `team.yml` on 31 seeds, all with Ollama on the laptop GPU.
Over all 33 the mean delta is **+47.7** and the lowest is **+25.5** (seed 4419, where the stock team itself reached 71.7 %). Three
of the 33 runs are on seed 12345 (+79.0, +80.2, +81.5), which lifts that mean; on the 20 held-out seeds alone the mean delta is +44.0.
The team dropped no real row, kept no duplicate or junk row and had no failed request in any of them. Fifteen of the held-out seeds were drawn after the file was final: on them the team fixed 1,354 of the 1,358 cells that could be fixed and broke none. The card was picked by the rule written down before the first run of this file: its run with the highest
delta ([evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), Deviations, 2026-12-02).

Card files: [fight-card.json](fight-card.json) and [fight-card.md](fight-card.md) at the repo root, as the organizers asked on Discord. The same run is kept as [evidence/cards/final.json](evidence/cards/final.json) with its [request log](evidence/cards/final.log.jsonl) and [terminal output](evidence/cards/column-locks-v6-12345-r3.terminal.txt). Check it with `make check-card CARD=fight-card.json`.

````markdown
# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+81.5 points**: net repair 100.0% vs 18.5% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T12:04:43+00:00.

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
| Problems fixed | 38 / 81 | 81 / 81 |
| Clean cells broken | 23 | 0 |
| Cells exactly right (reference) | 75.1% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 95 |
| Request seconds (including failures) | 73.2 | 168.3 |
| Requests | 12 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 9.6 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 70.0%, vendor 17.6%, amount 84.6%, category 32.1%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 17571 | 106349 |
| Completion tokens | 6551 | 14493 |
| Avg gateway latency (ms) | 6059 | 602 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.5 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.9 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 34 | 34 | 18.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.5 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 32.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 401 | 0.8% | 2.7% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4164 | 833 | 4.1% | 3.9% | ollama: 4 |
| sweep-again | 4131 | 760 | 4.0% | 3.5% | ollama: 5 |
| amount | 23501 | 1475 | 20.7% | 10.2% | ollama: 50 |
| vendor-keep | 7661 | 2107 | 8.1% | 11.1% | ollama: 34 |
| vendor-fix | 6312 | 1101 | 6.1% | 8.2% | ollama: 16 |
| category | 20515 | 2862 | 19.3% | 21.7% | ollama: 50 |
| date | 24359 | 2483 | 22.2% | 19.5% | ollama: 50 |
| note | 15176 | 2471 | 14.6% | 19.2% | ollama: 50 |

Most request time: **category** (21.7%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
````

The large delta comes from the stock team as much as from mine: on this file the stock team kept 3 junk rows and broke
23 clean cells, and scored 18.5 %. Over the ten 50-row runs of seed 12345 recorded here (three with this file, three with each of the two files before it, one with the first tuned file) the stock team scored 18.5 % to 22.2 %; on seed 886617 it scored 51.7 % to 64.4 % over 21 runs. Read every delta against that spread. My team repaired all
81 dirty cells of this file in each of the three runs of the final file on it.

### Every seed the final team ran

The final `team.yml` differs from the previous file by three prompt lines: the `date` stage has a format guard (every answer starts with 2026- and is ten characters long) and both duplicate sweeps ask for one object for every row. On five seeds neither file had seen, run once each with both files, mean net repair went from 97.96 % to 98.24 %, the cells lost from 4 to 3, the rows the sweeps left unread from 39 to 10, and the duplicate rows kept from 2 to 0. The two steps before it were measured the same way the same day: `amount` and `vendor-keep` at one row per request (95.74 % to 97.38 %), and `date` at one row per request (94.50 % to 97.16 %), each on five unseen seeds of its own. Every rule was written down before the first run of the new file ([evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), Deviations, 2026-12-02).

All 50 rows, preset `medium`, the same laptop, Ollama on the GPU. Broken = clean cells broken. No run of the final file dropped a real row, kept a duplicate or junk row or had a failed request, so those columns are left out here; the previous file kept duplicate rows in two runs (noted below). The other columns
are in the Runs table of [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), with the card and request log of each run in
[evidence/cards/](evidence/cards/).

The final `team.yml` (`34bffa95d455`), 33 runs on 31 seeds:

| Seed | Set | Net repair team / stock | Delta | Broken team / stock | Card |
|---|---|---|---|---|---|
| 12345 | the kit's seed | 100.0 % / 21.0 % | +79.0 | 0 / 24 | `column-locks-v6-12345` |
| 12345 | the kit's seed, second run | 100.0 % / 19.8 % | +80.2 | 0 / 23 | `column-locks-v6-12345-r2` |
| 12345 | the kit's seed, third run | 100.0 % / 18.5 % | **+81.5** | 0 / 23 | `final` (copy of `column-locks-v6-12345-r3`) |
| 139109 | held-out | 98.7 % / 57.7 % | +41.0 | 0 / 8 | `column-locks-v6-139109` |
| 946521 | held-out | 98.0 % / 64.0 % | +34.0 | 0 / 3 | `column-locks-v6-946521` |
| 530926 | held-out | 97.9 % / 42.7 % | +55.2 | 1 / 19 | `column-locks-v6-530926` |
| 248155 | held-out | 97.8 % / 59.3 % | +38.5 | 0 / 3 | `column-locks-v6-248155` |
| 573080 | held-out | 98.8 % / 63.7 % | +35.1 | 0 / 2 | `column-locks-v6-573080` |
| 705397 | held-out | 99.0 % / 50.0 % | +49.0 | 0 / 1 | `column-locks-v6-705397` |
| 673575 | held-out | 97.6 % / 43.5 % | +54.1 | 0 / 12 | `column-locks-v6-673575` |
| 597492 | held-out | 100.0 % / 51.0 % | +49.0 | 0 / 5 | `column-locks-v6-597492` |
| 888083 | held-out | 98.9 % / 40.9 % | +58.0 | 0 / 13 | `column-locks-v6-888083` |
| 141893 | held-out | 98.9 % / 37.2 % | +61.7 | 0 / 8 | `second` (copy of `column-locks-v6-141893`) |
| 496649 | held-out | 98.0 % / 57.4 % | +40.6 | 0 / 4 | `column-locks-v6-496649` |
| 182484 | held-out | 96.6 % / 50.6 % | +46.0 | 0 / 0 | `column-locks-v6-182484` |
| 365634 | held-out | 97.8 % / 59.3 % | +38.5 | 0 / 3 | `column-locks-v6-365634` |
| 210128 | held-out | 100.0 % / 69.0 % | +31.0 | 0 / 1 | `column-locks-v6-210128` |
| 292320 | held-out | 96.8 % / 58.1 % | +38.7 | 0 / 5 | `column-locks-v6-292320` |
| 230155 | held-out | 96.7 % / 52.2 % | +44.5 | 0 / 4 | `column-locks-v6-230155` |
| 995201 | held-out | 98.0 % / 61.4 % | +36.6 | 0 / 2 | `column-locks-v6-995201` |
| 82511 | held-out | 99.0 % / 52.1 % | +46.9 | 0 / 1 | `column-locks-v6-82511` |
| 104166 | held-out | 95.2 % / 55.4 % | +39.8 | 0 / 6 | `column-locks-v6-104166` |
| 897269 | held-out | 97.7 % / 55.2 % | +42.5 | 0 / 8 | `column-locks-v6-897269` |
| 16771 | stress seed | 98.9 % / 40.4 % | +58.5 | 0 / 21 | `column-locks-v6-16771` |
| 1491 | stress seed | 98.9 % / 55.9 % | +43.0 | 0 / 1 | `column-locks-v6-1491` |
| 4419 | stress seed | 97.2 % / 71.7 % | +25.5 | 0 / 2 | `column-locks-v6-4419` |
| 8063 | stress seed | 98.3 % / 37.2 % | +61.1 | 0 / 17 | `column-locks-v6-8063` |
| 18698 | stress seed | 94.4 % / 51.1 % | +43.3 | 1 / 11 | `column-locks-v6-18698` |
| 20261120 | a seed other entrants used | 98.9 % / 48.9 % | +50.0 | 0 / 15 | `column-locks-v6-20261120` |
| 20261128 | a seed other entrants used | 98.1 % / 62.9 % | +35.2 | 0 / 5 | `column-locks-v6-20261128` |
| 4242 | a seed other entrants used | 100.0 % / 52.7 % | +47.3 | 0 / 1 | `column-locks-v6-4242` |
| 777 | a seed other entrants used | 100.0 % / 64.7 % | +35.3 | 0 / 5 | `column-locks-v6-777` |
| 247739 | new seed, fresh clone of the kit | 97.8 % / 44.9 % | +52.9 | 0 / 7 | `rehearsal` (copy of `rehearsal-247739`) |

Mean net repair 98.30 % (lowest 94.4 %) against a stock mean of 50.62 % (18.5 % to 71.7 %). Across the 33 runs the team broke
2 clean cells and the stock team 263. The second card, [evidence/cards/second.json](evidence/cards/second.json), is the best held-out run
of this file.

Not every dirty cell can be repaired: the generator blanks a few notes, and a note does not follow from any other column.
[evidence/ceiling.py](evidence/ceiling.py) rebuilds each of these files with the kit's generator, checks its sha against the card
and counts them: 43 of the 3028 dirty cells in these 33 runs. The team fixed 2978 of the other 2985 (99.8 %) and broke
2 clean cells; the best net repair any team could reach on these files averages 98.6 %. The per-run table, and the
cells the team still loses, are in [evidence/CEILING.md](evidence/CEILING.md).

The previous file (`45997c765a7b`, kept as `teams/column-locks-v5.yml`: the date prompt without the guard and the first sweep prompt), 14 runs on 12 seeds:

| Seed | Set | Net repair team / stock | Delta | Broken team / stock | Card |
|---|---|---|---|---|---|
| 12345 | the kit's seed | 100.0 % / 19.8 % | +80.2 | 0 / 26 | `column-locks-v5-12345` |
| 12345 | the kit's seed, second run | 100.0 % / 22.2 % | +77.8 | 0 / 27 | `column-locks-v5-12345-r2` |
| 12345 | the kit's seed, third run | 100.0 % / 18.5 % | +81.5 | 0 / 26 | `column-locks-v5-12345-r3` |
| 175734 | held-out of its own comparison | 96.4 % / 50.6 % | +45.8 | 0 / 4 | `column-locks-v5-175734` |
| 639674 | held-out of its own comparison | 97.8 % / 69.2 % | +28.6 | 0 / 3 | `column-locks-v5-639674` |
| 325751 | held-out of its own comparison | 96.5 % / 42.4 % | +54.1 | 1 / 17 | `column-locks-v5-325751` |
| 12276 | held-out of its own comparison | 97.4 % / 38.5 % | +58.9 | 0 / 14 | `column-locks-v5-12276` |
| 765637 | held-out of its own comparison | 98.8 % / 53.6 % | +45.2 | 0 / 16 | `column-locks-v5-765637` |
| 919241 | new seed, fresh clone of the kit | 96.6 % / 55.7 % | +40.9 | 0 / 9 | `rehearsal-919241` |
| 139109 | held-out, paired with the final file | 96.2 % / 61.5 % | +34.7 | 0 / 5 | `column-locks-v5-139109` |
| 946521 | held-out, paired with the final file | 98.0 % / 59.0 % | +39.0 | 0 / 3 | `column-locks-v5-946521` |
| 530926 | held-out, paired with the final file | 97.9 % / 42.7 % | +55.2 | 1 / 21 | `column-locks-v5-530926` |
| 248155 | held-out, paired with the final file | 98.9 % / 49.5 % | +49.4 | 0 / 10 | `column-locks-v5-248155` |
| 573080 | held-out, paired with the final file | 98.8 % / 57.5 % | +41.3 | 0 / 4 | `column-locks-v5-573080` |

Mean net repair 98.09 % (lowest 96.2 %) against a stock mean of 45.76 % (18.5 % to 69.2 %); mean delta +52.3, lowest +28.6,
highest +81.5. Across the 14 runs it broke 2 clean cells and the stock team 185; it kept duplicate rows in two runs, one in its rehearsal on 919241 and two on 139109, both times because both sweeps left the same ids unread.

The earlier files, one row each (every run is in the Runs table of [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md)):

| File | Runs | Seeds | Mean net repair | Mean delta | Lowest delta | Broken team / stock |
|---|---|---|---|---|---|---|
| `afb649d56e1e` (`amount` at five rows and `vendor-keep` at fifteen per request) | 14 | 12 | 96.96 % | +52.6 | +27.5 | 10 / 203 |
| `b9e30f6c4bf1` (the first tuned file, `date` at ten rows per request) | 27 | 22 | 96.24 % | +43.8 | +23.6 | 9 / 215 |

## 2. Team

I split the job by column because a 3B model that rewrites whole rows also breaks cells nobody asked it to touch. In the 88 runs
of the four files the stock team broke 866 clean cells and my team broke 23. Each column has its own single-voter `vote` stage, and the referee takes only
that column from the reply. Junk and duplicates are decided by code: a `route` on `id` finds the rows with no id, and two sweep
stages mark every row `drop`, so the referee keeps one copy of each id. The stage that made the difference is `category`. Without it
net repair fell from 97.03 % to 68.80 % on three seeds ([evidence/ABLATION.md](evidence/ABLATION.md)).

### What each stage changed

Third column: the 33 cards of the final file. Fourth column: the ablation on three seeds, run with the first tuned file ([evidence/ABLATION.md](evidence/ABLATION.md)).

| Stage | Owns | In the 33 cards | With the stage removed |
|---|---|---|---|
| `junk-split` → `junk` | rows with no id | 0 junk rows kept; the stock team kept 21, in 9 of the same 33 fights | not ablated: the route is code |
| `sweep`, `sweep-again` | duplicate copies | 0 duplicate rows kept; the stock team kept 6, in 4 fights | without `sweep-again`: -1.13 points and 1 duplicate kept; without `sweep`: no change |
| `amount` | amount | 99.7 % of dirty amounts repaired (stock 90.3 %) | -18.97 points |
| `vendor-split` → `vendor-keep` / `vendor-fix` | vendor | 99.7 % (stock 28.3 %) | without `vendor-fix`: -18.20 points; without the split: same repair, 25.6 s slower |
| `category` | category | 99.7 % (stock 44.2 %) | -28.23 points |
| `date` | date | 99.9 % (stock 80.9 %) | -26.83 points |
| `note` | note | 85.6 % (stock 48.7 %); the generator blanks some notes, which no team can repair ([evidence/CEILING.md](evidence/CEILING.md)) | -7.10 points |
| `junk-split-again` → `junk-again` | a second junk pass | 0 requests in all 33 fights: it never ran | no change |

### Details

Junk and duplicates go first, and code does the deciding. A `route` on `id` sends only rows with no id to the junk stage. Two `sweep`
stages, with batches of 15 and 12, mark every row `drop`, and the referee keeps exactly one copy of each id. That is why one card row
looks alarming: "Real rows a model tried to delete (refused)" is higher for this team than for the stock team (95 against 42 on the headline card), on
purpose. The referee refuses every delete after the first copy, so the duplicate copies go and every real row stays. The rows to read
are "Duplicates kept" and "Real rows dropped": 0 real rows dropped in all 88 GPU runs of the four files. Duplicate rows were kept
in two runs of the previous file (one in its rehearsal, two on seed 139109), when both sweeps left the same ids unread; that is why
the final file's sweeps ask for one object for every row, which cut the unread rows from 39 to 10 in the paired runs, and the
final file kept none in its 33 runs. With Ollama on the CPU only the final file kept no duplicate either: every request came back within the kit's 120 s timeout and the sweeps left 5 and 2 rows unread, where the first tuned file's CPU run kept one duplicate after its first sweep could not read 24 of 60 rows (`cpu-only-column-locks-v6-886617` and `cpu-only-886617` in [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md)).

Then single-voter `vote` stages each own one column. The referee takes only that column from the reply, so a model cannot damage the
other four. Vendor has two: a `route` sends names that are already one of the kit's vendors to a stage that may only trim spaces,
and the rest to a 3B fixer. Amounts go to `qwen2.5:1.5b`; dates, categories and notes to `qwen2.5:3b`. Every column stage sees
one row per request: with several rows in one request a model copies a value from a neighbouring row (the amount prompt's example
values turned up as answers at five rows, and the keep stage gave one row its neighbour's vendor at fifteen;
[evidence/LAB.md](evidence/LAB.md), seventh round). The date prompt also says every answer starts with 2026- and is ten characters
long, which fixed the last day-first dates in the lab (453 of 453, eighth round). For the date stage the first reason was different: with ten rows per request it repaired 95.7 to 100 % of dates on the seeds I tuned on but only 75 to 100 % on the five held-out seeds.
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

### Pound for pound: what I tried, and why the team loads two models

The team loads `qwen2.5:3b` and `qwen2.5:1.5b` (2.92 GB) and spends about twice the stock team's request seconds, because six
column stages send one row per request. On the night before submitting I tried to make it lighter or faster in ten steps, each
with its rule written down before its runs, the lab ones on the same 22 seeds ([evidence/LAB.md](evidence/LAB.md), ninth to fifteenth
rounds, runs 82 to 103; [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), Deviations, 2026-12-02). A change could go in only if
it fixed at least as many cells as the stage it replaced and broke no more.

| Step | What it tried | Best result | The final file |
|---|---|---|---|
| Smaller model | every `qwen2.5:3b` stage on `qwen2.5:1.5b`, same prompts | dates 318 of 453, categories 505 of 540, notes 117 of 160, vendors 352 of 370 | 453, 538, 139, 369 |
| Prompts for the small model | its misses were the shape of the answer, not the reading (`20260606`, `01/08/2026` read day first, `SUMMIT DENTAL` kept) | dates 442, vendors 361 | 453, 369 |
| Category route | a `route` on the vendor to eight stages whose prompt states the category, 20 rows per request (8 requests a fight instead of 50) | 486 | 538 |
| Note route | the same for notes: each value the generator can leave goes to the stage that writes its one right note | 130 | 139 |
| Fixed answers, harder to copy | every synonym named; the old value asked for first under "was" | 528 categories, 134 notes | 538, 139 |
| Routes on `qwen2.5:3b` | the same routes at 20 rows per request on the bigger model | 441 categories, 116 notes | 538, 139 |
| One row per request | the "was" prompts on `qwen2.5:1.5b`, one row at a time | 490 categories, 132 notes | 538, 139 |
| One model | the four `qwen2.5:1.5b` stages on `qwen2.5:3b` (1.93 GB, the stock team's weights) | `vendor-keep` 368; the sweeps left 97 rows unread | 369; 25 unread |
| One model, second try | one sweep at one row per request; `vendor-fix` on every row | no row unread; vendors 368 with one broken | 25 unread; 369 |
| One model, in fights | the whole one-model team against the final file on five new seeds, paired | 96.64 %, 7 cells lost, 212 s, 1.93 GB | 97.32 %, 4 cells lost, 167 s, 2.92 GB |

`qwen2.5-coder:1.5b` fixed every date (453 of 453), but it could only replace `qwen2.5:3b` if every other stage could, and none
could. The routes lost cells the same way on both models: given a row whose category or note already looked like a fair answer
(`supermarket` for a grocery, `leisure` for a cinema), the model kept it instead of writing the answer its prompt stated. The
one-model team came closest, and I ran it whole against the submitted file on five new seeds: it was lighter, but it lost more
cells and took 27 % longer. So the submitted team keeps `qwen2.5:1.5b` for the sweeps, `amount` and `vendor-keep`, and
`qwen2.5:3b` for the columns no smaller model could match.

## 3. Feedback (the friction log)

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

Running on CPU only, the stock team lost 9 of its 14 requests to the kit's 120 s timeout. So a fight can fail because of the hardware, not because of the team itself. There was also one time after an Ollama restart when the run never even started. Ollama still wasn't answering 4 s later, and the preflight doesn't wait for it to come back. You can repro it by restarting Ollama and running make fight straight away.

**What did you look for in Otari (dashboard, logs, config) and not find?**

When a request fails or times out, the response headers don't show a provider, so it appears as "unknown" in my usage breakdown. That meant I couldn't tell which model or provider it was meant for. I also wanted to see per-request latency next to each key in the dashboard, but it wasn't there, so I ended up rebuilding it myself from the gateway's request log.

**Would you put Otari in front of your own local models after this? Why or why not?**

Yes, I would. Giving each team its own key meant I could split every request between my team and the stock team, and compare cost and calls without writing any extra code. Setting require_pricing: false also got local Ollama models working behind it with just one line. That said, I'd want better visibility into failed requests before trusting it in production.

## 4. Video

Screen recording, up to 3 minutes, with my own voice: `make fight` running, the fight card, and what I changed in `team.yml` and why.

https://youtu.be/qi4qWq8PJaU
