# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+40.2 points**: net repair 97.8% vs 57.6% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-28T12:37:01+00:00.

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
| Net repair | 57.6% | **97.8%** (+40.2) |
| Problems fixed | 56 / 92 | 90 / 92 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 84.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 95 |
| Request seconds (including failures) | 76.1 | 150.2 |
| Requests | 12 | 142 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.8 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 40.0%, amount 94.4%, category 37.9%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 142 |
| Errors | 0 | 0 |
| Prompt tokens | 17436 | 63685 |
| Completion tokens | 6411 | 12646 |
| Avg gateway latency (ms) | 6295 | 1000 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.9 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.6 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 6.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 12.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 40.3 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 24.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 39.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.6% | 2.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3994 | 833 | 6.3% | 4.6% | ollama: 4 |
| sweep-again | 3911 | 760 | 6.1% | 4.4% | ollama: 5 |
| amount | 7006 | 1053 | 10.6% | 6.2% | ollama: 10 |
| vendor-keep | 2543 | 819 | 4.4% | 4.5% | ollama: 3 |
| vendor-fix | 5523 | 930 | 8.5% | 8.5% | ollama: 14 |
| category | 20528 | 3010 | 30.8% | 26.8% | ollama: 50 |
| date | 4818 | 2081 | 9.0% | 16.6% | ollama: 5 |
| note | 15190 | 2840 | 23.6% | 26.1% | ollama: 50 |

Most request time: **category** (26.8%). Most tokens: **category** (30.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
