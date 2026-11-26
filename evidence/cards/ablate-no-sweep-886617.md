# Fight card: Otari Fight Night

**ablate-no-sweep** beat the stock team by **+38.0 points**: net repair 96.6% vs 58.6% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T01:07:33+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-sweep.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 58.6% | **96.6%** (+38.0) |
| Problems fixed | 65 / 87 | 84 / 87 |
| Clean cells broken | 14 | 0 |
| Cells exactly right (reference) | 86.2% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 38 |
| Request seconds (including failures) | 75.9 | 131.6 |
| Requests | 13 | 139 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 30.4 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 28.6%, amount 100.0%, category 63.6%, note 87.5%

Repair rate per column, yours: date 95.8%, vendor 92.9%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 139 |
| Errors | 0 | 0 |
| Prompt tokens | 19028 | 60274 |
| Completion tokens | 6680 | 11695 |
| Avg gateway latency (ms) | 5800 | 911 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 60 | 6.5 | 4 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 5.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 9.8 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.3% | 3.5% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep-again | 4484 | 820 | 7.4% | 4.9% | ollama: 5 |
| amount | 6996 | 1053 | 11.2% | 6.8% | ollama: 10 |
| vendor-keep | 2604 | 807 | 4.7% | 4.5% | ollama: 3 |
| vendor-fix | 5126 | 784 | 8.2% | 7.4% | ollama: 13 |
| category | 20523 | 2981 | 32.7% | 28.3% | ollama: 50 |
| date | 4808 | 2034 | 9.5% | 17.6% | ollama: 5 |
| note | 15189 | 2807 | 25.0% | 27.1% | ollama: 50 |

Most request time: **category** (28.3%). Most tokens: **category** (32.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-sweep.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `7998e91d0f0f`, stock `13571dac3037`.
