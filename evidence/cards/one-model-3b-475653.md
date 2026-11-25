# Fight card: Otari Fight Night

**one-model-3b** beat the stock team by **+51.1 points**: net repair 87.5% vs 36.4% on 50 rows (56 messy, 88 problems), preset `medium`. Generated 2026-11-25T22:46:15+00:00.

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
| Net repair | 36.4% | **87.5%** (+51.1) |
| Problems fixed | 40 / 88 | 81 / 88 |
| Clean cells broken | 8 | 4 |
| Cells exactly right (reference) | 77.6% | 95.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 34 | 86 |
| Request seconds (including failures) | 75.0 | 196.5 |
| Requests | 12 | 143 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 18.9 | 45.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.2%, vendor 18.2%, amount 46.7%, category 46.2%, note 25.0%

Repair rate per column, yours: date 94.1%, vendor 100.0%, amount 86.7%, category 96.2%, note 62.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 143 |
| Errors | 0 | 0 |
| Prompt tokens | 17462 | 63855 |
| Completion tokens | 6674 | 16389 |
| Avg gateway latency (ms) | 6215 | 1332 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 3 | 55 | 27.9 | 0 | 0 |
| sweep-again | qwen2.5:3b | 4 | 50 | 35.4 | 8 | 0 |
| amount | qwen2.5:3b | 5 | 50 | 13.5 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 3 | 28 | 6.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 22 | 22 | 19.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.2% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3776 | 2488 | 7.8% | 14.2% | ollama: 3 |
| sweep-again | 3689 | 3157 | 8.5% | 18.0% | ollama: 4 |
| amount | 4927 | 1094 | 7.5% | 6.8% | ollama: 5 |
| vendor-keep | 2100 | 545 | 3.3% | 3.4% | ollama: 3 |
| vendor-fix | 8662 | 1520 | 12.7% | 9.7% | ollama: 22 |
| category | 20533 | 2886 | 29.2% | 18.7% | ollama: 50 |
| date | 4814 | 2049 | 8.6% | 11.8% | ollama: 5 |
| note | 15178 | 2612 | 22.2% | 17.2% | ollama: 50 |

Most request time: **category** (18.7%). Most tokens: **category** (29.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-3b.yml SEED=475653 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2cb23bf6c944`. Team file sha256 `8ea1d0d65db6`, stock `13571dac3037`.
