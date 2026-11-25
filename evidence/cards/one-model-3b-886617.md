# Fight card: Otari Fight Night

**one-model-3b** beat the stock team by **+34.5 points**: net repair 92.0% vs 57.5% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-25T22:00:14+00:00.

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
| Team file | `teams/stock.yml` | `teams/one-model-3b.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 57.5% | **92.0%** (+34.5) |
| Problems fixed | 64 / 87 | 82 / 87 |
| Clean cells broken | 14 | 2 |
| Cells exactly right (reference) | 85.8% | 97.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 49 | 89 |
| Request seconds (including failures) | 74.7 | 207.0 |
| Requests | 13 | 135 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 29.8 | 47.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 68.2%, note 75.0%

Repair rate per column, yours: date 95.8%, vendor 78.6%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 135 |
| Errors | 0 | 0 |
| Prompt tokens | 19032 | 60950 |
| Completion tokens | 6674 | 17586 |
| Avg gateway latency (ms) | 5708 | 1498 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 3 | 60 | 41.7 | 1 | 0 |
| sweep-again | qwen2.5:3b | 4 | 50 | 34.9 | 0 | 0 |
| amount | qwen2.5:3b | 5 | 50 | 13.0 | 1 | 0 |
| vendor-keep | qwen2.5:3b | 4 | 39 | 9.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 11 | 11 | 8.6 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 22.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.2% | 2.2% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4070 | 3776 | 10.0% | 20.1% | ollama: 3 |
| sweep-again | 3693 | 3153 | 8.7% | 16.9% | ollama: 4 |
| amount | 4925 | 1075 | 7.6% | 6.3% | ollama: 5 |
| vendor-keep | 2876 | 762 | 4.6% | 4.5% | ollama: 4 |
| vendor-fix | 4337 | 688 | 6.4% | 4.1% | ollama: 11 |
| category | 20515 | 2967 | 29.9% | 18.1% | ollama: 50 |
| date | 4805 | 2035 | 8.7% | 11.0% | ollama: 5 |
| note | 15185 | 2721 | 22.8% | 16.7% | ollama: 50 |

Most request time: **sweep** (20.1%). Most tokens: **category** (29.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-3b.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `8ea1d0d65db6`, stock `13571dac3037`.
