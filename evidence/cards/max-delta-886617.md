# Fight card: Otari Fight Night

**max-delta** beat the stock team by **+40.3 points**: net repair 96.6% vs 56.3% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-25T21:55:31+00:00.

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
| Team file | `teams/stock.yml` | `teams/max-delta.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 56.3% | **96.6%** (+40.3) |
| Problems fixed | 64 / 87 | 84 / 87 |
| Clean cells broken | 15 | 0 |
| Cells exactly right (reference) | 85.4% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 49 | 84 |
| Request seconds (including failures) | 75.5 | 135.9 |
| Requests | 13 | 140 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.2 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 68.2%, note 75.0%

Repair rate per column, yours: date 95.8%, vendor 92.9%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 140 |
| Errors | 0 | 0 |
| Prompt tokens | 19023 | 63386 |
| Completion tokens | 6709 | 12219 |
| Avg gateway latency (ms) | 5772 | 935 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 3 | 60 | 6.4 | 4 | 0 |
| sweep-again | qwen2.5:1.5b | 4 | 50 | 5.7 | 3 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 37 | 6.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 9.9 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.1 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.3% | 3.4% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4070 | 801 | 6.4% | 4.7% | ollama: 3 |
| sweep-again | 3695 | 713 | 5.8% | 4.2% | ollama: 4 |
| amount | 6996 | 1053 | 10.6% | 6.7% | ollama: 10 |
| vendor-keep | 2435 | 825 | 4.3% | 4.5% | ollama: 2 |
| vendor-fix | 5126 | 784 | 7.8% | 7.3% | ollama: 13 |
| category | 20523 | 2954 | 31.1% | 27.3% | ollama: 50 |
| date | 4808 | 2034 | 9.0% | 17.0% | ollama: 5 |
| note | 15189 | 2646 | 23.6% | 24.9% | ollama: 50 |

Most request time: **category** (27.3%). Most tokens: **category** (31.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/max-delta.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `575b7c3cbb11`, stock `13571dac3037`.
