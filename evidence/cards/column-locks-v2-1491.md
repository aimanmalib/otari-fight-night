# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+43.0 points**: net repair 96.8% vs 53.8% on 50 rows (71 messy, 93 problems), preset `medium`. Generated 2026-11-26T00:19:46+00:00.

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
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 53.8% | **96.8%** (+43.0) |
| Problems fixed | 51 / 93 | 90 / 93 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 82.8% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 35 | 7 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 76 |
| Request seconds (including failures) | 87.2 | 139.3 |
| Requests | 15 | 146 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.9 | 33.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 81.5%, vendor 25.0%, amount 76.2%, category 35.3%, note 25.0%

Repair rate per column, yours: date 92.6%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 15 | 146 |
| Errors | 0 | 0 |
| Prompt tokens | 21710 | 65358 |
| Completion tokens | 7787 | 12515 |
| Avg gateway latency (ms) | 5777 | 919 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 4.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 69 | 7.9 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.5 | 7 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 34 | 5.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 12.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 22.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 348 | 358 | 0.9% | 2.8% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4962 | 1000 | 7.7% | 5.7% | ollama: 5 |
| sweep-again | 3881 | 655 | 5.8% | 3.9% | ollama: 5 |
| amount | 6977 | 1067 | 10.3% | 6.5% | ollama: 10 |
| vendor-keep | 2424 | 637 | 3.9% | 3.6% | ollama: 3 |
| vendor-fix | 6300 | 1054 | 9.4% | 9.2% | ollama: 16 |
| category | 20507 | 2907 | 30.1% | 26.3% | ollama: 50 |
| date | 4793 | 2038 | 8.8% | 16.5% | ollama: 5 |
| note | 15166 | 2799 | 23.1% | 25.5% | ollama: 50 |

Most request time: **category** (26.3%). Most tokens: **category** (30.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=1491 PRESET=medium ROWS=50 make fight`. Messy file sha256 `9a22475cb158`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
