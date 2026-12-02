# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+40.6 points**: net repair 98.0% vs 57.4% on 50 rows (63 messy, 101 problems), preset `medium`. Generated 2026-12-02T15:32:03+00:00.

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
| Net repair | 57.4% | **98.0%** (+40.6) |
| Problems fixed | 62 / 101 | 99 / 101 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 82.8% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 3 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 59 | 90 |
| Request seconds (including failures) | 80.9 | 178.6 |
| Requests | 13 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.7 | 33.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.6%, vendor 24.0%, amount 94.4%, category 59.3%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 18940 | 107651 |
| Completion tokens | 7088 | 14652 |
| Avg gateway latency (ms) | 6184 | 630 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 7.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 18.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 29 | 29 | 15.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 21 | 21 | 17.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.4 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 379 | 0.8% | 2.4% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4491 | 893 | 4.4% | 4.1% | ollama: 4 |
| sweep-again | 4169 | 760 | 4.0% | 3.6% | ollama: 5 |
| amount | 23538 | 1332 | 20.3% | 10.5% | ollama: 50 |
| vendor-keep | 6552 | 1718 | 6.8% | 8.9% | ollama: 29 |
| vendor-fix | 8286 | 1314 | 7.8% | 9.5% | ollama: 21 |
| category | 20532 | 2962 | 19.2% | 21.5% | ollama: 50 |
| date | 24356 | 2473 | 21.9% | 18.9% | ollama: 50 |
| note | 15183 | 2821 | 14.7% | 20.6% | ollama: 50 |

Most request time: **category** (21.5%). Most tokens: **date** (21.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=496649 PRESET=medium ROWS=50 make fight`. Messy file sha256 `7d6e05a50d68`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
