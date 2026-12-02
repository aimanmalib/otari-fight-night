# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+60.2 points**: net repair 97.4% vs 37.2% on 50 rows (57 messy, 78 problems), preset `medium`. Generated 2026-12-02T08:48:48+00:00.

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
| Net repair | 37.2% | **97.4%** (+60.2) |
| Problems fixed | 43 / 78 | 76 / 78 |
| Clean cells broken | 14 | 0 |
| Cells exactly right (reference) | 80.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 15 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 79 |
| Request seconds (including failures) | 82.0 | 148.5 |
| Requests | 12 | 185 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 19.3 | 33.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 70.6%, vendor 8.3%, amount 87.5%, category 54.2%, note 33.3%

Repair rate per column, yours: date 94.1%, vendor 100.0%, amount 100.0%, category 95.8%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 185 |
| Errors | 0 | 0 |
| Prompt tokens | 17592 | 81150 |
| Completion tokens | 6949 | 12329 |
| Avg gateway latency (ms) | 6792 | 759 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.7 | 2 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.0 | 13 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.4 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 38 | 6.5 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.6 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 39.1 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.6 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.5% | 2.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4061 | 803 | 5.2% | 4.5% | ollama: 4 |
| sweep-again | 3913 | 565 | 4.8% | 3.4% | ollama: 5 |
| amount | 7008 | 1064 | 8.6% | 6.3% | ollama: 10 |
| vendor-keep | 2674 | 790 | 3.7% | 4.4% | ollama: 3 |
| vendor-fix | 4734 | 831 | 6.0% | 7.2% | ollama: 12 |
| category | 20543 | 2965 | 25.1% | 26.3% | ollama: 50 |
| date | 22840 | 2473 | 27.1% | 22.6% | ollama: 50 |
| note | 15205 | 2518 | 19.0% | 22.9% | ollama: 50 |

Most request time: **category** (26.3%). Most tokens: **date** (27.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12276 PRESET=medium ROWS=50 make fight`. Messy file sha256 `a72f21d1aea5`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
