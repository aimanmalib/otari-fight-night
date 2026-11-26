# Fight card: Otari Fight Night

**ablate-no-vendor-split** beat the stock team by **+33.4 points**: net repair 96.6% vs 63.2% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T01:39:30+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-vendor-split.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 63.2% | **96.6%** (+33.4) |
| Problems fixed | 64 / 87 | 84 / 87 |
| Clean cells broken | 9 | 0 |
| Cells exactly right (reference) | 87.5% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 11 | 20 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 50 | 76 |
| Request seconds (including failures) | 75.4 | 160.0 |
| Requests | 13 | 177 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.7 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 28.6%, amount 100.0%, category 63.6%, note 75.0%

Repair rate per column, yours: date 100.0%, vendor 92.9%, amount 94.7%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 177 |
| Errors | 0 | 0 |
| Prompt tokens | 19022 | 75946 |
| Completion tokens | 6648 | 13815 |
| Avg gateway latency (ms) | 5760 | 869 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.0 | 15 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 5.7 | 4 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 50 | 50 | 41.4 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 379 | 1.0% | 2.7% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 653 | 5.5% | 3.1% | ollama: 4 |
| sweep-again | 3958 | 700 | 5.2% | 3.5% | ollama: 5 |
| amount | 6995 | 1053 | 9.0% | 5.5% | ollama: 10 |
| vendor-fix | 19652 | 3346 | 25.6% | 25.9% | ollama: 50 |
| category | 20523 | 2895 | 26.1% | 22.9% | ollama: 50 |
| date | 4809 | 2034 | 7.6% | 14.5% | ollama: 5 |
| note | 15189 | 2755 | 20.0% | 21.9% | ollama: 50 |

Most request time: **vendor-fix** (25.9%). Most tokens: **category** (26.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6658
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-vendor-split.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `2a0a12e88a20`, stock `13571dac3037`.
