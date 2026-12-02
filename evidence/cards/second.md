# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+61.7 points**: net repair 98.9% vs 37.2% on 50 rows (60 messy, 94 problems), preset `medium`. Generated 2026-12-02T14:59:42+00:00.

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
| Net repair | 37.2% | **98.9%** (+61.7) |
| Problems fixed | 43 / 94 | 93 / 94 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 76.4% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 47 | 93 |
| Request seconds (including failures) | 78.1 | 174.5 |
| Requests | 12 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 19.3 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 40.7%, vendor 21.1%, amount 85.7%, category 36.8%, note 37.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 17587 | 106444 |
| Completion tokens | 6817 | 14739 |
| Avg gateway latency (ms) | 6441 | 621 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 3.1 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 7.1 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.8 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 18.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 34 | 34 | 19.1 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.8 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 524 | 259 | 0.6% | 1.8% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4278 | 863 | 4.2% | 4.1% | ollama: 4 |
| sweep-again | 4130 | 760 | 4.0% | 3.9% | ollama: 5 |
| amount | 23500 | 1452 | 20.6% | 10.3% | ollama: 50 |
| vendor-keep | 7671 | 2120 | 8.1% | 10.9% | ollama: 34 |
| vendor-fix | 6288 | 1070 | 6.1% | 7.6% | ollama: 16 |
| category | 20514 | 2914 | 19.3% | 21.7% | ollama: 50 |
| date | 24350 | 2461 | 22.1% | 19.0% | ollama: 50 |
| note | 15189 | 2840 | 14.9% | 20.8% | ollama: 50 |

Most request time: **category** (21.7%). Most tokens: **date** (22.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=141893 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4b310c04c040`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
