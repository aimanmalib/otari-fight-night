# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+46.0 points**: net repair 96.6% vs 50.6% on 50 rows (59 messy, 87 problems), preset `medium`. Generated 2026-12-02T15:36:19+00:00.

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
| Net repair | 50.6% | **96.6%** (+46.0) |
| Problems fixed | 44 / 87 | 84 / 87 |
| Clean cells broken | 0 | 0 |
| Cells exactly right (reference) | 82.0% | 98.8% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 23 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 94 |
| Request seconds (including failures) | 72.6 | 179.9 |
| Requests | 12 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 26.2 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 80.0%, vendor 9.1%, amount 60.0%, category 44.0%, note 27.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 72.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 17558 | 105209 |
| Completion tokens | 6388 | 15776 |
| Avg gateway latency (ms) | 6014 | 646 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 6.1 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.9 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 42 | 42 | 26.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 8 | 8 | 6.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 39.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 520 | 541 | 0.9% | 3.4% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4243 | 848 | 4.2% | 3.8% | ollama: 4 |
| sweep-again | 4149 | 760 | 4.1% | 3.5% | ollama: 5 |
| amount | 23517 | 1553 | 20.7% | 9.5% | ollama: 50 |
| vendor-keep | 9497 | 3042 | 10.4% | 14.6% | ollama: 42 |
| vendor-fix | 3148 | 549 | 3.1% | 3.8% | ollama: 8 |
| category | 20544 | 2949 | 19.4% | 20.9% | ollama: 50 |
| date | 24380 | 2469 | 22.2% | 18.5% | ollama: 50 |
| note | 15211 | 3065 | 15.1% | 22.0% | ollama: 50 |

Most request time: **note** (22.0%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=182484 PRESET=medium ROWS=50 make fight`. Messy file sha256 `66ce7493a596`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
