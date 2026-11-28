# Submission

Entry for the **Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1** (Fight Night). Team: `team.yml` (sha256 `b9e30f6c4bf1`)
with its prompts in [prompts/column-locks/](prompts/column-locks/). Every number below comes from
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), where every recorded run is listed.

## 1. Fight card

This is my best card, not a typical one: +59.1 is the highest delta of the 21 recorded 50-row runs of the final `team.yml` on 16
seeds. Over all 21 runs the mean delta is **+42.4** and the lowest is **+23.6** (seed 4419, where the stock team itself reached
73.6 %). The team kept no duplicate or junk row, dropped no real row and had no failed request in any of them. The card was picked
by a rule written down before the held-out runs ([evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), Pre-registration and
Deviations).

Card files: [evidence/cards/final.json](evidence/cards/final.json) · [final.md](evidence/cards/final.md) ·
[request log](evidence/cards/final.log.jsonl). Check it with `make check-card CARD=evidence/cards/final.json`: it printed PASS in a
fresh clone of the kit with only `team.yml` and `prompts/` copied in, on my laptop and on a second machine.

````markdown
# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+59.1 points**: net repair 95.5% vs 36.4% on 50 rows (56 messy, 88 problems), preset `medium`. Generated 2026-11-25T23:08:15+00:00.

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
| Net repair | 36.4% | **95.5%** (+59.1) |
| Problems fixed | 40 / 88 | 84 / 88 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 77.6% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 16 | 16 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 33 | 81 |
| Request seconds (including failures) | 73.1 | 136.0 |
| Requests | 12 | 148 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 18.9 | 32.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.4%, vendor 18.2%, amount 60.0%, category 42.3%, note 25.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 93.3%, category 100.0%, note 62.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 148 |
| Errors | 0 | 0 |
| Prompt tokens | 17460 | 65821 |
| Completion tokens | 6482 | 11992 |
| Avg gateway latency (ms) | 6053 | 881 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 5.5 | 11 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.7 | 5 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 29 | 4.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 21 | 21 | 18.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.4 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3983 | 668 | 6.0% | 4.0% | ollama: 4 |
| sweep-again | 3896 | 685 | 5.9% | 4.2% | ollama: 5 |
| amount | 6991 | 1058 | 10.3% | 6.5% | ollama: 10 |
| vendor-keep | 1986 | 569 | 3.3% | 3.2% | ollama: 2 |
| vendor-fix | 8269 | 1450 | 12.5% | 13.4% | ollama: 21 |
| category | 20530 | 2880 | 30.1% | 26.7% | ollama: 50 |
| date | 4812 | 2047 | 8.8% | 17.0% | ollama: 5 |
| note | 15178 | 2597 | 22.8% | 24.4% | ollama: 50 |

Most request time: **category** (26.7%). Most tokens: **category** (30.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=475653 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2cb23bf6c944`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
````

The headline delta is helped by a low stock run. On the same seed the final team ran a second time with the same 95.5 % and won by
+51.2, because the stock team scored 44.3 % that time. In the six stock runs recorded on 475653 the stock team scored 33.0 % to
44.3 %; in the 21 on 886617, 51.7 % to 64.4 %. Read every delta against that spread.

### Every seed the final team ran

All 50 rows, preset `medium`, the same `team.yml` (`b9e30f6c4bf1`), the same laptop. Broken = clean cells broken. No run had a kept
duplicate, a kept junk row, a dropped real row or a failed request, so those columns are left out here; they are in the Runs table of
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), with the card and request log of each run in [evidence/cards/](evidence/cards/).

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
| 475653 | tuning | 95.5 % / 36.4 % | **+59.1** | 0 / 8 | `final` (copy of `column-locks-v2-475653`) |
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

Mean net repair 96.77 % (lowest 92.0 %) against a stock mean of 54.32 % (36.4 % to 73.6 %). Across the 21 runs the team broke 6 clean
cells and the stock team 143. On the five held-out seeds alone, which were not run until the team was chosen, the mean delta is +41.8
and the lowest +36.2. The second card, [evidence/cards/second.json](evidence/cards/second.json), is the best held-out run.

## 2. Team

I split the job by column. A 3B model that rewrites whole rows also breaks cells nobody asked it to touch: the stock team broke 8
clean cells on seed 475653 and my team broke 0.

Junk and duplicates go first, and code does the deciding. A `route` on `id` sends only rows with no id to the junk stage. Two `sweep`
stages, with batches of 15 and 12, mark every row `drop`, and the referee keeps exactly one copy of each id. That is why one card row
looks alarming: "Real rows a model tried to delete (refused)" is higher for this team than for the stock team (81 against 33), on
purpose. The referee refuses every delete after the first copy, so the duplicate copies go and every real row stays. The rows to read
are "Duplicates kept" and "Real rows dropped": 0 and 0 in each of the 21 GPU runs of this team. One extra run with Ollama on the
CPU only kept one duplicate, because the first sweep could not read 24 of its 60 rows (`cpu-only-886617` in
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md)).

Then single-voter `vote` stages each own one column. The referee takes only that column from the reply, so a model cannot damage the
other four. Vendor has two: a `route` sends names that are already one of the kit's vendors to a stage that may only trim spaces,
and the rest to a 3B fixer that sees one row per request. Amounts go to `qwen2.5:1.5b`; dates, categories and notes to `qwen2.5:3b`.
Batch sizes keep every request under 3,300 tokens (the largest in any run of this team was 2,543), because Ollama's default context is
4,096 tokens and a longer request is cut without an error.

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
