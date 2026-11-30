# Submission

Entry for the **Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1** (Fight Night). Team: `team.yml` (sha256 `b9e30f6c4bf1`)
with its prompts in [prompts/column-locks/](prompts/column-locks/). Every number below comes from
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), where every recorded run is listed.

## 1. Fight card

Seed 12345 is the seed the kit's AGENTS.md uses for the run before submitting. The stock team keeps three junk rows on that file,
so every team's delta is large there. Read the mean and the lowest next to it.

+71.6 is the highest delta of the 22 recorded 50-row runs of the final `team.yml` on 17 seeds, all with Ollama on the laptop GPU.
Over all 22 the mean delta is **+43.8** and the lowest is **+23.6** (seed 4419, where the stock team itself reached 73.6 %). The
team kept no duplicate or junk row, dropped no real row and had no failed request in any of them. The card was picked by the rule
written down before the held-out runs: the run of the final file with the highest delta ([evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md),
Pre-registration and Deviations). The 12345 run was made on 2026-11-30, after the team was frozen, and changed no file.

Card files: [evidence/cards/final.json](evidence/cards/final.json) · [final.md](evidence/cards/final.md) ·
[request log](evidence/cards/final.log.jsonl) · [terminal output](evidence/cards/column-locks-v2-12345.terminal.txt). Check it
with `make check-card CARD=evidence/cards/final.json`: it printed PASS in a fresh clone of the kit with only `team.yml` and
`prompts/` copied in, on my laptop and on a second machine.

````markdown
# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+71.6 points**: net repair 93.8% vs 22.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-30T18:32:27+00:00.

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
| Net repair | 22.2% | **93.8%** (+71.6) |
| Problems fixed | 41 / 81 | 76 / 81 |
| Clean cells broken | 23 | 0 |
| Cells exactly right (reference) | 76.2% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 6 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 89 |
| Request seconds (including failures) | 74.5 | 145.3 |
| Requests | 12 | 146 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 11.5 | 32.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 70.0%, vendor 23.5%, amount 84.6%, category 39.3%, note 33.3%

Repair rate per column, yours: date 75.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 146 |
| Errors | 0 | 0 |
| Prompt tokens | 17566 | 64599 |
| Completion tokens | 6531 | 12560 |
| Avg gateway latency (ms) | 6166 | 954 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.7 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.7 | 6 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 34 | 5.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 39.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 401 | 1.2% | 3.2% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3968 | 833 | 6.2% | 4.6% | ollama: 4 |
| sweep-again | 3886 | 670 | 5.9% | 3.9% | ollama: 5 |
| amount | 6981 | 1057 | 10.4% | 6.4% | ollama: 10 |
| vendor-keep | 2422 | 662 | 4.0% | 3.6% | ollama: 3 |
| vendor-fix | 6312 | 1101 | 9.6% | 9.4% | ollama: 16 |
| category | 20515 | 2897 | 30.3% | 25.6% | ollama: 50 |
| date | 4809 | 2048 | 8.9% | 16.4% | ollama: 5 |
| note | 15176 | 2891 | 23.4% | 26.8% | ollama: 50 |

Most request time: **note** (26.8%). Most tokens: **category** (30.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
````

The large delta comes from the stock team as much as from mine: on this file the stock team kept three junk rows and broke 23
clean cells, and scored 22.2 %. Seed 12345 has only this one 50-row run, so I cannot show the stock team's spread on it; on seed
475653 the stock team scored 33.0 % to 44.3 % over the six runs within the request limit, and on 886617 51.7 % to 64.4 % over 21. Read every delta against that
spread. The weakest column on this card is `date` (75.0 %); see Limits in the [README](README.md#limits).

### Every seed the final team ran

All 50 rows, preset `medium`, the same `team.yml` (`b9e30f6c4bf1`), the same laptop, Ollama on the GPU. Broken = clean cells
broken. No run had a kept duplicate, a kept junk row, a dropped real row or a failed request, so those columns are left out here;
they are in the Runs table of [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), with the card and request log of each run in
[evidence/cards/](evidence/cards/).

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
| 588998 | held-out | 92.0 % / 46.0 % | +46.0 | 0 / 6 | `second` (copy of `column-locks-v2-588998`) |
| 257837 | held-out | 93.7 % / 54.7 % | +39.0 | 0 / 0 | `column-locks-v2-257837` |
| 988644 | held-out | 94.0 % / 57.8 % | +36.2 | 0 / 5 | `column-locks-v2-988644` |
| 39782 | held-out | 98.7 % / 54.4 % | +44.3 | 0 / 5 | `column-locks-v2-39782` |
| 547456 | held-out | 98.9 % / 55.4 % | +43.5 | 0 / 8 | `column-locks-v2-547456` |
| 483325 | new seed, fresh clone of the kit | 97.7 % / 51.1 % | +46.6 | 0 / 3 | `rehearsal` |
| 12345 | the kit's seed, run after the team was frozen | 93.8 % / 22.2 % | **+71.6** | 0 / 23 | `final` (copy of `column-locks-v2-12345`) |

Mean net repair 96.63 % (lowest 92.0 %) against a stock mean of 52.86 % (22.2 % to 73.6 %). Across the 22 runs the team broke 6 clean
cells and the stock team 166. On the five held-out seeds alone, which were not run until the team was chosen, the mean delta is +41.8
and the lowest +36.2. The second card, [evidence/cards/second.json](evidence/cards/second.json), is the best held-out run.

## 2. Team

I split the job by column because a 3B model that rewrites whole rows also breaks cells nobody asked it to touch. In 22 runs the
stock team broke 166 clean cells and my team broke 6. Each column has its own single-voter `vote` stage, and the referee takes only
that column from the reply. Junk and duplicates are decided by code: a `route` on `id` finds the rows with no id, and two sweep
stages mark every row `drop`, so the referee keeps one copy of each id. The stage that made the difference is `category`. Without it
net repair fell from 97.03 % to 68.80 % on three seeds ([evidence/ABLATION.md](evidence/ABLATION.md)).

### Details

Junk and duplicates go first, and code does the deciding. A `route` on `id` sends only rows with no id to the junk stage. Two `sweep`
stages, with batches of 15 and 12, mark every row `drop`, and the referee keeps exactly one copy of each id. That is why one card row
looks alarming: "Real rows a model tried to delete (refused)" is higher for this team than for the stock team (89 against 43 on the headline card), on
purpose. The referee refuses every delete after the first copy, so the duplicate copies go and every real row stays. The rows to read
are "Duplicates kept" and "Real rows dropped": 0 and 0 in each of the 22 GPU runs of this team. One extra run with Ollama on the
CPU only kept one duplicate, because the first sweep could not read 24 of its 60 rows (`cpu-only-886617` in
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md)).

Then single-voter `vote` stages each own one column. The referee takes only that column from the reply, so a model cannot damage the
other four. Vendor has two: a `route` sends names that are already one of the kit's vendors to a stage that may only trim spaces,
and the rest to a 3B fixer that sees one row per request. Amounts go to `qwen2.5:1.5b`; dates, categories and notes to `qwen2.5:3b`.
Batch sizes keep every request under 3,300 tokens (the largest in any run of this team was 2,543), because Ollama's default context is
4,096 tokens and a longer request is cut without an error: the limit was read with `ollama ps` (Deviations, 2026-11-25, in
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md#pre-registration)), and the one fight that went over it is kept apart in
[evidence/over-limit/](evidence/over-limit/).

The stage that made the difference was `category`. Without it net repair fell from 97.03 % to 68.80 % on the three tuning seeds
([evidence/ABLATION.md](evidence/ABLATION.md)). Every column stage carries 7 to 28 points. No stage was removed: the first `sweep`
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
