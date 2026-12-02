# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+42.5 points**: net repair 97.7% vs 55.2% on 50 rows (61 messy, 87 problems), preset `medium`. Generated 2026-12-02T17:20:18+00:00.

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
| Net repair | 55.2% | **97.7%** (+42.5) |
| Problems fixed | 56 / 87 | 85 / 87 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 84.7% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 86 |
| Request seconds (including failures) | 83.1 | 166.5 |
| Requests | 14 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.6 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 86.4%, vendor 35.7%, amount 94.1%, category 48.0%, note 44.4%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 77.8%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 19873 | 105063 |
| Completion tokens | 7208 | 14484 |
| Avg gateway latency (ms) | 5899 | 602 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 2.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 6.6 | 8 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 52 | 6.9 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 42 | 42 | 24.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 8 | 8 | 6.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.3 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 181 | 183 | 0.3% | 1.2% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4450 | 788 | 4.4% | 3.9% | ollama: 4 |
| sweep-again | 4242 | 775 | 4.2% | 4.1% | ollama: 5 |
| amount | 23496 | 1425 | 20.8% | 9.7% | ollama: 50 |
| vendor-keep | 9479 | 2798 | 10.3% | 14.8% | ollama: 42 |
| vendor-fix | 3151 | 549 | 3.1% | 4.1% | ollama: 8 |
| category | 20525 | 2819 | 19.5% | 21.8% | ollama: 50 |
| date | 24352 | 2465 | 22.4% | 19.7% | ollama: 50 |
| note | 15187 | 2682 | 14.9% | 20.6% | ollama: 50 |

Most request time: **category** (21.8%). Most tokens: **date** (22.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=897269 PRESET=medium ROWS=50 make fight`. Messy file sha256 `206b69f6bc2c`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
