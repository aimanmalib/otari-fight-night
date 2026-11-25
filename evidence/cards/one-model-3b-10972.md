# Fight card: Otari Fight Night

**one-model-3b** beat the stock team by **+7.6 points**: net repair 72.8% vs 65.2% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-25T22:23:36+00:00.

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
| Net repair | 65.2% | **72.8%** (+7.6) |
| Problems fixed | 63 / 92 | 75 / 92 |
| Clean cells broken | 3 | 8 |
| Cells exactly right (reference) | 87.2% | 90.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 6 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 90 |
| Request seconds (including failures) | 82.3 | 206.0 |
| Requests | 12 | 134 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 33.8 | 37.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 33.3%, amount 100.0%, category 55.2%, note 50.0%

Repair rate per column, yours: date 91.7%, vendor 80.0%, amount 61.1%, category 89.7%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 134 |
| Errors | 0 | 0 |
| Prompt tokens | 17381 | 60655 |
| Completion tokens | 7385 | 17415 |
| Avg gateway latency (ms) | 6822 | 1499 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 3 | 55 | 39.8 | 6 | 0 |
| sweep-again | qwen2.5:3b | 4 | 50 | 35.3 | 0 | 0 |
| amount | qwen2.5:3b | 5 | 50 | 13.4 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 4 | 38 | 9.1 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.6% | 1.7% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3787 | 3575 | 9.4% | 19.3% | ollama: 3 |
| sweep-again | 3690 | 3178 | 8.8% | 17.1% | ollama: 4 |
| amount | 4924 | 1100 | 7.7% | 6.5% | ollama: 5 |
| vendor-keep | 2823 | 745 | 4.6% | 4.4% | ollama: 4 |
| vendor-fix | 4725 | 832 | 7.1% | 5.0% | ollama: 12 |
| category | 20526 | 2892 | 30.0% | 17.8% | ollama: 50 |
| date | 4816 | 2037 | 8.8% | 11.2% | ollama: 5 |
| note | 15192 | 2736 | 23.0% | 16.9% | ollama: 50 |

Most request time: **sweep** (19.3%). Most tokens: **category** (30.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-3b.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `8ea1d0d65db6`, stock `13571dac3037`.
