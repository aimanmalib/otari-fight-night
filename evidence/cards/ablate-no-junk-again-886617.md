# Fight card: Otari Fight Night

**ablate-no-junk-again** beat the stock team by **+32.2 points**: net repair 96.6% vs 64.4% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T00:56:52+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-junk-again.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 64.4% | **96.6%** (+32.2) |
| Problems fixed | 64 / 87 | 84 / 87 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 87.8% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 11 | 32 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 49 | 61 |
| Request seconds (including failures) | 74.4 | 134.8 |
| Requests | 13 | 143 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 33.4 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 63.6%, note 87.5%

Repair rate per column, yours: date 95.8%, vendor 92.9%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 143 |
| Errors | 0 | 0 |
| Prompt tokens | 19021 | 64088 |
| Completion tokens | 6662 | 12116 |
| Avg gateway latency (ms) | 5691 | 908 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.2 | 18 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 52 | 5.5 | 13 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 5.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 9.7 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.4 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 22.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.3% | 3.4% | ollama: 3 |
| sweep | 4276 | 608 | 6.4% | 3.8% | ollama: 4 |
| sweep-again | 4022 | 672 | 6.2% | 4.1% | ollama: 5 |
| amount | 6996 | 1053 | 10.6% | 6.5% | ollama: 10 |
| vendor-keep | 2604 | 732 | 4.4% | 4.2% | ollama: 3 |
| vendor-fix | 5126 | 784 | 7.8% | 7.2% | ollama: 13 |
| category | 20523 | 2939 | 30.8% | 27.0% | ollama: 50 |
| date | 4808 | 2034 | 9.0% | 17.0% | ollama: 5 |
| note | 15189 | 2885 | 23.7% | 26.8% | ollama: 50 |

Most request time: **category** (27.0%). Most tokens: **category** (30.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-junk-again.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `0789eb7997f7`, stock `13571dac3037`.
