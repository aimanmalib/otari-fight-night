# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+40.2 points**: net repair 97.7% vs 57.5% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T03:10:47+00:00.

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
| Team file | `teams/stock.yml` | `teams/column-locks-v3.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 57.5% | **97.7%** (+40.2) |
| Problems fixed | 64 / 87 | 85 / 87 |
| Clean cells broken | 14 | 0 |
| Cells exactly right (reference) | 85.8% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 48 | 90 |
| Request seconds (including failures) | 74.6 | 136.1 |
| Requests | 13 | 143 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.8 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 68.2%, note 75.0%

Repair rate per column, yours: date 95.8%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 143 |
| Errors | 0 | 0 |
| Prompt tokens | 19032 | 64406 |
| Completion tokens | 6604 | 12172 |
| Avg gateway latency (ms) | 5698 | 913 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.9 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 6.8 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 5.5 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 10.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.2% | 3.6% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4472 | 878 | 7.0% | 5.0% | ollama: 4 |
| sweep-again | 4147 | 760 | 6.4% | 4.7% | ollama: 5 |
| amount | 6996 | 1053 | 10.5% | 6.5% | ollama: 10 |
| vendor-keep | 2604 | 713 | 4.3% | 4.1% | ollama: 3 |
| vendor-fix | 5126 | 867 | 7.8% | 8.0% | ollama: 13 |
| category | 20522 | 2917 | 30.6% | 27.0% | ollama: 50 |
| date | 4807 | 2034 | 8.9% | 16.9% | ollama: 5 |
| note | 15188 | 2541 | 23.2% | 24.2% | ollama: 50 |

Most request time: **category** (27.0%). Most tokens: **category** (30.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7426
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/column-locks-v3.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `a0837c4fb13f`, stock `13571dac3037`.
