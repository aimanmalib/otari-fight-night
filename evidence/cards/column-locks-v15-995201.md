# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+36.6 points**: net repair 98.0% vs 61.4% on 50 rows (64 messy, 101 problems), preset `medium`. Generated 2026-12-02T17:30:13+00:00.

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
| Net repair | 61.4% | **98.0%** (+36.6) |
| Problems fixed | 66 / 101 | 99 / 101 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 84.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 47 | 40 |
| Request seconds (including failures) | 81.4 | 209.7 |
| Requests | 14 | 314 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 31.8 | 50.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.7%, vendor 18.8%, amount 95.2%, category 60.7%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 314 |
| Errors | 0 | 0 |
| Prompt tokens | 20048 | 117014 |
| Completion tokens | 7266 | 15803 |
| Avg gateway latency (ms) | 5776 | 621 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 1.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 61 | 61 | 50.0 | 0 | 0 |
| amount | qwen2.5:3b | 50 | 50 | 24.4 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 36 | 36 | 20.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 12.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.1 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 540 | 124 | 0.5% | 0.8% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 19130 | 3923 | 17.4% | 23.9% | ollama: 61 |
| amount | 23533 | 1480 | 18.8% | 11.6% | ollama: 50 |
| vendor-keep | 8135 | 1422 | 7.2% | 9.6% | ollama: 36 |
| vendor-fix | 5537 | 983 | 4.9% | 5.8% | ollama: 14 |
| category | 20557 | 2743 | 17.5% | 16.7% | ollama: 50 |
| date | 24384 | 2486 | 20.2% | 15.6% | ollama: 50 |
| note | 15198 | 2642 | 13.4% | 16.1% | ollama: 50 |

Most request time: **sweep** (23.9%). Most tokens: **date** (20.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=995201 PRESET=medium ROWS=50 make fight`. Messy file sha256 `59d80856c326`. Team file sha256 `d4c5d4764f77`, stock `13571dac3037`.
