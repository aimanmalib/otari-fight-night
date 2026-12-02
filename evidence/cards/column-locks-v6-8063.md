# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+61.1 points**: net repair 98.3% vs 37.2% on 50 rows (60 messy, 121 problems), preset `medium`. Generated 2026-12-02T16:06:30+00:00.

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
| Net repair | 37.2% | **98.3%** (+61.1) |
| Problems fixed | 62 / 121 | 119 / 121 |
| Clean cells broken | 17 | 0 |
| Cells exactly right (reference) | 69.6% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 92 |
| Request seconds (including failures) | 84.0 | 176.0 |
| Requests | 12 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 19.3 | 33.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 73.3%, vendor 7.4%, amount 84.2%, category 48.5%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 17850 | 108222 |
| Completion tokens | 7114 | 14581 |
| Avg gateway latency (ms) | 6956 | 629 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 7.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 7.2 | 1 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 24 | 24 | 11.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 26 | 26 | 22.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.0 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 0.8% | 2.7% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4300 | 848 | 4.2% | 4.2% | ollama: 4 |
| sweep-again | 4147 | 745 | 4.0% | 4.1% | ollama: 5 |
| amount | 23515 | 1489 | 20.4% | 9.7% | ollama: 50 |
| vendor-keep | 5410 | 1207 | 5.4% | 6.7% | ollama: 24 |
| vendor-fix | 10255 | 1760 | 9.8% | 12.5% | ollama: 26 |
| category | 20529 | 2923 | 19.1% | 21.0% | ollama: 50 |
| date | 24347 | 2472 | 21.8% | 19.0% | ollama: 50 |
| note | 15175 | 2728 | 14.6% | 20.2% | ollama: 50 |

Most request time: **category** (21.0%). Most tokens: **date** (21.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=8063 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2954eb4e2566`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
