# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+58.9 points**: net repair 97.4% vs 38.5% on 50 rows (57 messy, 78 problems), preset `medium`. Generated 2026-12-02T09:14:03+00:00.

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
| Net repair | 38.5% | **97.4%** (+58.9) |
| Problems fixed | 44 / 78 | 76 / 78 |
| Clean cells broken | 14 | 0 |
| Cells exactly right (reference) | 80.8% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 21 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 39 | 73 |
| Request seconds (including failures) | 79.9 | 167.9 |
| Requests | 12 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 19.9 | 33.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 76.5%, vendor 16.7%, amount 87.5%, category 50.0%, note 33.3%

Repair rate per column, yours: date 94.1%, vendor 100.0%, amount 100.0%, category 95.8%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 17591 | 103580 |
| Completion tokens | 6852 | 14318 |
| Avg gateway latency (ms) | 6616 | 607 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 2.1 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 5.9 | 6 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 4.4 | 15 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 38 | 38 | 22.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 183 | 0.3% | 1.2% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4061 | 743 | 4.1% | 3.5% | ollama: 4 |
| sweep-again | 3913 | 535 | 3.8% | 2.6% | ollama: 5 |
| amount | 23526 | 1481 | 21.2% | 10.0% | ollama: 50 |
| vendor-keep | 8586 | 2506 | 9.4% | 13.2% | ollama: 38 |
| vendor-fix | 4734 | 831 | 4.7% | 6.3% | ollama: 12 |
| category | 20543 | 2984 | 20.0% | 23.0% | ollama: 50 |
| date | 22840 | 2485 | 21.5% | 19.8% | ollama: 50 |
| note | 15205 | 2570 | 15.1% | 20.3% | ollama: 50 |

Most request time: **category** (23.0%). Most tokens: **date** (21.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12276 PRESET=medium ROWS=50 make fight`. Messy file sha256 `a72f21d1aea5`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
