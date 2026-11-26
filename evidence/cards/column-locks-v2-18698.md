# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+48.9 points**: net repair 95.6% vs 46.7% on 50 rows (74 messy, 90 problems), preset `medium`. Generated 2026-11-26T00:31:21+00:00.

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
| Net repair | 46.7% | **95.6%** (+48.9) |
| Problems fixed | 57 / 90 | 87 / 90 |
| Clean cells broken | 15 | 1 |
| Cells exactly right (reference) | 81.9% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 48 | 82 |
| Request seconds (including failures) | 95.6 | 148.5 |
| Requests | 15 | 156 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 24.2 | 32.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.2%, vendor 41.7%, amount 87.5%, category 60.9%, note 40.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 70.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 15 | 156 |
| Errors | 0 | 0 |
| Prompt tokens | 21510 | 68271 |
| Completion tokens | 8444 | 13232 |
| Avg gateway latency (ms) | 6309 | 914 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 7 | 7 | 6.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 67 | 7.6 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.2 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 28 | 4.1 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 22 | 22 | 18.6 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 1254 | 566 | 2.2% | 4.5% | ollama: 7 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4886 | 940 | 7.1% | 5.1% | ollama: 5 |
| sweep-again | 3919 | 760 | 5.7% | 4.2% | ollama: 5 |
| amount | 7014 | 1059 | 9.9% | 6.0% | ollama: 10 |
| vendor-keep | 1940 | 534 | 3.0% | 2.8% | ollama: 2 |
| vendor-fix | 8677 | 1526 | 12.5% | 12.5% | ollama: 22 |
| category | 20551 | 2928 | 28.8% | 24.6% | ollama: 50 |
| date | 4834 | 2051 | 8.4% | 15.7% | ollama: 5 |
| note | 15196 | 2868 | 22.2% | 24.5% | ollama: 50 |

Most request time: **category** (24.6%). Most tokens: **category** (28.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=18698 PRESET=medium ROWS=50 make fight`. Messy file sha256 `e4234aff563a`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
