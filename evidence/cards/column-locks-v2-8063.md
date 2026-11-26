# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+53.7 points**: net repair 97.5% vs 43.8% on 50 rows (60 messy, 121 problems), preset `medium`. Generated 2026-11-26T00:27:15+00:00.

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
| Net repair | 43.8% | **97.5%** (+53.7) |
| Problems fixed | 66 / 121 | 119 / 121 |
| Clean cells broken | 13 | 1 |
| Cells exactly right (reference) | 72.8% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 4 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 89 |
| Request seconds (including failures) | 79.7 | 155.1 |
| Requests | 12 | 155 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 22.7 | 33.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 7.4%, amount 89.5%, category 48.5%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 155 |
| Errors | 0 | 0 |
| Prompt tokens | 17844 | 67997 |
| Completion tokens | 7077 | 14370 |
| Avg gateway latency (ms) | 6609 | 965 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.7 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 16.1 | 4 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.7 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 24 | 3.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 26 | 26 | 21.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.3 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.2% | 3.0% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4104 | 848 | 6.0% | 4.3% | ollama: 4 |
| sweep-again | 3902 | 2218 | 7.4% | 10.4% | ollama: 5 |
| amount | 6998 | 1060 | 9.8% | 5.6% | ollama: 10 |
| vendor-keep | 1693 | 467 | 2.6% | 2.3% | ollama: 2 |
| vendor-fix | 10255 | 1760 | 14.6% | 13.9% | ollama: 26 |
| category | 20528 | 2889 | 28.4% | 23.4% | ollama: 50 |
| date | 4799 | 2037 | 8.3% | 15.0% | ollama: 5 |
| note | 15174 | 2682 | 21.7% | 22.0% | ollama: 50 |

Most request time: **category** (23.4%). Most tokens: **category** (28.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=8063 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2954eb4e2566`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
