# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+57.4 points**: net repair 96.8% vs 39.4% on 50 rows (61 messy, 94 problems), preset `medium`. Generated 2026-12-02T04:07:59+00:00.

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
| Net repair | 39.4% | **96.8%** (+57.4) |
| Problems fixed | 53 / 94 | 93 / 94 |
| Clean cells broken | 16 | 2 |
| Cells exactly right (reference) | 78.1% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 86 |
| Request seconds (including failures) | 84.4 | 143.9 |
| Requests | 14 | 149 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 20.4 | 33.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 77.3%, vendor 19.0%, amount 93.8%, category 42.3%, note 66.7%

Repair rate per column, yours: date 95.5%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 149 |
| Errors | 0 | 0 |
| Prompt tokens | 19830 | 66189 |
| Completion tokens | 7311 | 12439 |
| Avg gateway latency (ms) | 5983 | 929 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 6.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 58 | 7.0 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.8 | 5 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 30 | 4.1 | 2 | 0 |
| vendor-fix | qwen2.5:3b | 20 | 20 | 17.4 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 24.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 529 | 541 | 1.4% | 4.3% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4183 | 848 | 6.4% | 4.9% | ollama: 4 |
| sweep-again | 3931 | 685 | 5.9% | 4.1% | ollama: 5 |
| amount | 7026 | 1064 | 10.3% | 6.4% | ollama: 10 |
| vendor-keep | 2046 | 517 | 3.3% | 2.8% | ollama: 2 |
| vendor-fix | 7898 | 1393 | 11.8% | 12.1% | ollama: 20 |
| category | 20544 | 2877 | 29.8% | 25.4% | ollama: 50 |
| date | 4836 | 2052 | 8.8% | 16.8% | ollama: 5 |
| note | 15196 | 2462 | 22.5% | 23.3% | ollama: 50 |

Most request time: **category** (25.4%). Most tokens: **category** (29.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=156124 PRESET=medium ROWS=50 make fight`. Messy file sha256 `7777086b2859`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
