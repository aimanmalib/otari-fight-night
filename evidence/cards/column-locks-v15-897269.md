# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+37.9 points**: net repair 95.4% vs 57.5% on 50 rows (61 messy, 87 problems), preset `medium`. Generated 2026-12-02T17:44:56+00:00.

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
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 57.5% | **95.4%** (+37.9) |
| Problems fixed | 53 / 87 | 84 / 87 |
| Clean cells broken | 3 | 1 |
| Cells exactly right (reference) | 85.2% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 34 | 39 |
| Request seconds (including failures) | 80.0 | 207.6 |
| Requests | 14 | 311 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 29.8 | 49.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 86.4%, vendor 28.6%, amount 94.1%, category 40.0%, note 44.4%

Repair rate per column, yours: date 100.0%, vendor 92.9%, amount 100.0%, category 100.0%, note 77.8%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 311 |
| Errors | 0 | 0 |
| Prompt tokens | 19873 | 115491 |
| Completion tokens | 7136 | 16168 |
| Avg gateway latency (ms) | 5651 | 631 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 2.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 60 | 60 | 47.0 | 0 | 0 |
| amount | qwen2.5:3b | 50 | 50 | 21.5 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 40 | 40 | 25.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 10 | 10 | 8.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.7 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.6 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 181 | 183 | 0.3% | 1.0% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 18786 | 3821 | 17.2% | 22.6% | ollama: 60 |
| amount | 23496 | 1471 | 19.0% | 10.4% | ollama: 50 |
| vendor-keep | 9032 | 1979 | 8.4% | 12.4% | ollama: 40 |
| vendor-fix | 3932 | 680 | 3.5% | 3.9% | ollama: 10 |
| category | 20525 | 2796 | 17.7% | 17.2% | ollama: 50 |
| date | 24352 | 2465 | 20.4% | 15.7% | ollama: 50 |
| note | 15187 | 2773 | 13.6% | 16.8% | ollama: 50 |

Most request time: **sweep** (22.6%). Most tokens: **date** (20.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=897269 PRESET=medium ROWS=50 make fight`. Messy file sha256 `206b69f6bc2c`. Team file sha256 `d4c5d4764f77`, stock `13571dac3037`.
