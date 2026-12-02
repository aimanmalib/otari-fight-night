# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+94.3 points**: net repair 98.9% vs 4.6% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-12-02T18:52:53+00:00.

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
| Net repair | 4.6% | **98.9%** (+94.3) |
| Problems fixed | 15 / 87 | 86 / 87 |
| Clean cells broken | 11 | 0 |
| Cells exactly right (reference) | 60.8% | 99.6% |
| Duplicates kept | 6 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 94 | 7 |
| Failed requests (timeouts, gateway errors) | 9 | 0 |
| Real rows a model tried to delete (refused) | 7 | 84 |
| Request seconds (including failures) | 1468.9 | 2506.9 |
| Requests | 14 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 2.4 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 25.0%, vendor 7.1%, amount 26.3%, category 13.6%, note 0.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 19994 | 106279 |
| Completion tokens | 6809 | 15506 |
| Avg gateway latency (ms) | 114463 | 9530 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 66.1 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 132.9 | 5 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 100.8 | 2 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 214.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 37 | 37 | 278.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 178.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 561.3 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 496.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 477.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 0.8% | 2.6% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4472 | 833 | 4.4% | 5.3% | ollama: 4 |
| sweep-again | 4205 | 730 | 4.1% | 4.0% | ollama: 5 |
| amount | 23516 | 1779 | 20.8% | 8.5% | ollama: 50 |
| vendor-keep | 8349 | 3059 | 9.4% | 11.1% | ollama: 37 |
| vendor-fix | 5126 | 867 | 4.9% | 7.1% | ollama: 13 |
| category | 20522 | 2963 | 19.3% | 22.4% | ollama: 50 |
| date | 24357 | 2469 | 22.0% | 19.8% | ollama: 50 |
| note | 15188 | 2397 | 14.4% | 19.0% | ollama: 50 |

Most request time: **category** (22.4%). Most tokens: **date** (22.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
