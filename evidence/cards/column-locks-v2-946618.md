# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+45.9 points**: net repair 95.3% vs 49.4% on 50 rows (57 messy, 85 problems), preset `medium`. Generated 2026-12-02T04:00:21+00:00.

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
| Net repair | 49.4% | **95.3%** (+45.9) |
| Problems fixed | 55 / 85 | 81 / 85 |
| Clean cells broken | 13 | 0 |
| Cells exactly right (reference) | 82.8% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 11 | 15 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 53 | 79 |
| Request seconds (including failures) | 76.6 | 129.9 |
| Requests | 12 | 136 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 25.6 | 32.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.0%, vendor 9.1%, amount 86.7%, category 60.0%, note 66.7%

Repair rate per column, yours: date 95.0%, vendor 100.0%, amount 86.7%, category 100.0%, note 88.9%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 136 |
| Errors | 0 | 0 |
| Prompt tokens | 17407 | 61464 |
| Completion tokens | 6752 | 11597 |
| Avg gateway latency (ms) | 6349 | 920 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.7 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 4.7 | 15 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 42 | 6.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 8 | 8 | 6.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.5 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.7% | 2.7% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3997 | 848 | 6.6% | 5.2% | ollama: 4 |
| sweep-again | 3863 | 535 | 6.0% | 3.6% | ollama: 5 |
| amount | 6958 | 1054 | 11.0% | 6.9% | ollama: 10 |
| vendor-keep | 2867 | 819 | 5.0% | 4.8% | ollama: 3 |
| vendor-fix | 3154 | 545 | 5.1% | 5.2% | ollama: 8 |
| category | 20499 | 2788 | 31.9% | 27.4% | ollama: 50 |
| date | 4788 | 2034 | 9.3% | 18.0% | ollama: 5 |
| note | 15166 | 2654 | 24.4% | 26.2% | ollama: 50 |

Most request time: **category** (27.4%). Most tokens: **category** (31.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=946618 PRESET=medium ROWS=50 make fight`. Messy file sha256 `0e7874153f76`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
