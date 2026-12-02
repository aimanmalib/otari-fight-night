# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+59.4 points**: net repair 99.0% vs 39.6% on 50 rows (63 messy, 96 problems), preset `medium`. Generated 2026-12-02T17:35:22+00:00.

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
| Net repair | 39.6% | **99.0%** (+59.4) |
| Problems fixed | 50 / 96 | 95 / 96 |
| Clean cells broken | 12 | 0 |
| Cells exactly right (reference) | 76.1% | 99.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 41 | 43 |
| Request seconds (including failures) | 80.7 | 225.6 |
| Requests | 13 | 313 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 20.5 | 51.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 72.0%, vendor 30.4%, amount 87.5%, category 40.0%, note 14.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 85.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 313 |
| Errors | 0 | 0 |
| Prompt tokens | 18900 | 117408 |
| Completion tokens | 7111 | 17023 |
| Avg gateway latency (ms) | 6169 | 668 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 6 | 6 | 9.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 57 | 57 | 46.8 | 0 | 0 |
| amount | qwen2.5:3b | 50 | 50 | 22.4 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 30 | 30 | 18.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 20 | 20 | 17.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.5 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 34.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 41.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 1065 | 810 | 1.4% | 4.1% | ollama: 6 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 17904 | 3696 | 16.1% | 20.8% | ollama: 57 |
| amount | 23557 | 1484 | 18.6% | 9.9% | ollama: 50 |
| vendor-keep | 6786 | 1360 | 6.1% | 8.3% | ollama: 30 |
| vendor-fix | 7907 | 1411 | 6.9% | 7.7% | ollama: 20 |
| category | 20567 | 2750 | 17.3% | 15.7% | ollama: 50 |
| date | 24398 | 2474 | 20.0% | 15.3% | ollama: 50 |
| note | 15224 | 3038 | 13.6% | 18.2% | ollama: 50 |

Most request time: **sweep** (20.8%). Most tokens: **date** (20.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=82511 PRESET=medium ROWS=50 make fight`. Messy file sha256 `0c137dc83112`. Team file sha256 `d4c5d4764f77`, stock `13571dac3037`.
