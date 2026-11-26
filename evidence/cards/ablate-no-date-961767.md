# Fight card: Otari Fight Night

**ablate-no-date** beat the stock team by **+3.3 points**: net repair 71.1% vs 67.8% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T02:13:18+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-date.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 67.8% | **71.1%** (+3.3) |
| Problems fixed | 63 / 90 | 66 / 90 |
| Clean cells broken | 2 | 2 |
| Cells exactly right (reference) | 88.4% | 89.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 23 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 70 |
| Request seconds (including failures) | 81.1 | 111.5 |
| Requests | 13 | 140 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 35.1 | 24.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.6%, vendor 27.8%, amount 100.0%, category 60.9%, note 87.5%

Repair rate per column, yours: date 0.0%, vendor 100.0%, amount 94.4%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 140 |
| Errors | 0 | 0 |
| Prompt tokens | 18877 | 59664 |
| Completion tokens | 7180 | 9930 |
| Avg gateway latency (ms) | 6197 | 754 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.9 | 7 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 4.9 | 15 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.7 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.3 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 12.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 177 | 1.3% | 2.1% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 773 | 7.2% | 5.3% | ollama: 4 |
| sweep-again | 3901 | 635 | 6.5% | 4.4% | ollama: 5 |
| amount | 6996 | 1056 | 11.6% | 7.8% | ollama: 10 |
| vendor-keep | 2562 | 713 | 4.7% | 4.8% | ollama: 3 |
| vendor-fix | 5511 | 963 | 9.3% | 11.4% | ollama: 14 |
| category | 20532 | 2965 | 33.8% | 33.5% | ollama: 50 |
| note | 15168 | 2648 | 25.6% | 30.6% | ollama: 50 |

Most request time: **category** (33.5%). Most tokens: **category** (33.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 5954
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-date.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `5ee4cd46892b`, stock `13571dac3037`.
