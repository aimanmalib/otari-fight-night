# Fight card: Otari Fight Night

**one-model-3b** beat the stock team by **+28.8 points**: net repair 84.4% vs 55.6% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-25T22:11:54+00:00.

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
| Net repair | 55.6% | **84.4%** (+28.8) |
| Problems fixed | 56 / 90 | 84 / 90 |
| Clean cells broken | 6 | 8 |
| Cells exactly right (reference) | 82.8% | 94.4% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 16 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 88 |
| Request seconds (including failures) | 78.0 | 204.5 |
| Requests | 13 | 141 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 28.8 | 43.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 73.9%, vendor 33.3%, amount 83.3%, category 56.5%, note 62.5%

Repair rate per column, yours: date 91.3%, vendor 94.4%, amount 88.9%, category 95.7%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 141 |
| Errors | 0 | 0 |
| Prompt tokens | 18970 | 62831 |
| Completion tokens | 6962 | 17160 |
| Avg gateway latency (ms) | 5966 | 1410 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 3 | 60 | 39.5 | 3 | 0 |
| sweep-again | qwen2.5:3b | 4 | 50 | 34.9 | 0 | 0 |
| amount | qwen2.5:3b | 5 | 50 | 13.1 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 4 | 34 | 8.1 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.4 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 32.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 177 | 1.1% | 1.1% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4064 | 3553 | 9.5% | 19.3% | ollama: 3 |
| sweep-again | 3688 | 3140 | 8.5% | 17.1% | ollama: 4 |
| amount | 4923 | 1088 | 7.5% | 6.4% | ollama: 5 |
| vendor-keep | 2615 | 656 | 4.1% | 4.0% | ollama: 4 |
| vendor-fix | 6294 | 1096 | 9.2% | 6.5% | ollama: 16 |
| category | 20526 | 2931 | 29.3% | 18.4% | ollama: 50 |
| date | 4818 | 2045 | 8.6% | 11.3% | ollama: 5 |
| note | 15181 | 2474 | 22.1% | 15.8% | ollama: 50 |

Most request time: **sweep** (19.3%). Most tokens: **category** (29.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-3b.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `8ea1d0d65db6`, stock `13571dac3037`.
