# Fight card: Otari Fight Night

**ablate-no-date** beat the stock team by **+10.3 points**: net repair 67.8% vs 57.5% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T02:10:02+00:00.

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
| Net repair | 57.5% | **67.8%** (+10.3) |
| Problems fixed | 63 / 87 | 59 / 87 |
| Clean cells broken | 13 | 0 |
| Cells exactly right (reference) | 85.8% | 87.6% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 26 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 49 | 73 |
| Request seconds (including failures) | 75.2 | 113.8 |
| Requests | 13 | 142 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.8 | 23.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 63.6%, note 75.0%

Repair rate per column, yours: date 0.0%, vendor 85.7%, amount 94.7%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 142 |
| Errors | 0 | 0 |
| Prompt tokens | 19026 | 60754 |
| Completion tokens | 6659 | 10095 |
| Avg gateway latency (ms) | 5752 | 760 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 4.8 | 17 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 5.3 | 7 | 0 |
| amount | qwen2.5:1.5b | 11 | 51 | 9.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 5.8 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 10.8 | 1 | 0 |
| category | qwen2.5:3b | 51 | 51 | 37.7 | 0 | 0 |
| note | qwen2.5:3b | 51 | 51 | 35.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.3% | 4.1% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 623 | 6.9% | 4.2% | ollama: 4 |
| sweep-again | 3958 | 670 | 6.5% | 4.6% | ollama: 5 |
| amount | 7466 | 1076 | 12.1% | 8.1% | ollama: 11 |
| vendor-keep | 2603 | 770 | 4.8% | 5.1% | ollama: 3 |
| vendor-fix | 5517 | 851 | 9.0% | 9.5% | ollama: 14 |
| category | 20931 | 2985 | 33.8% | 33.2% | ollama: 51 |
| note | 15459 | 2711 | 25.6% | 31.3% | ollama: 51 |

Most request time: **category** (33.2%). Most tokens: **category** (33.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 5954
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-date.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `5ee4cd46892b`, stock `13571dac3037`.
