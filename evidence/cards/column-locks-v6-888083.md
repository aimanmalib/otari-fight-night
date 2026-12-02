# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+58.0 points**: net repair 98.9% vs 40.9% on 50 rows (55 messy, 88 problems), preset `medium`. Generated 2026-12-02T14:55:27+00:00.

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
| Net repair | 40.9% | **98.9%** (+58.0) |
| Problems fixed | 49 / 88 | 87 / 88 |
| Clean cells broken | 13 | 0 |
| Cells exactly right (reference) | 79.2% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 97 |
| Request seconds (including failures) | 76.2 | 171.1 |
| Requests | 12 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 21.2 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 72.7%, vendor 18.8%, amount 71.4%, category 57.7%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 90.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 17315 | 105574 |
| Completion tokens | 6570 | 14692 |
| Avg gateway latency (ms) | 6316 | 619 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 4.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 53 | 6.6 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.6 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 38 | 38 | 20.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 354 | 363 | 0.6% | 2.4% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4075 | 788 | 4.0% | 3.9% | ollama: 4 |
| sweep-again | 4163 | 760 | 4.1% | 3.9% | ollama: 5 |
| amount | 23531 | 1363 | 20.7% | 9.4% | ollama: 50 |
| vendor-keep | 8583 | 2305 | 9.1% | 12.2% | ollama: 38 |
| vendor-fix | 4751 | 838 | 4.6% | 6.0% | ollama: 12 |
| category | 20545 | 2949 | 19.5% | 21.9% | ollama: 50 |
| date | 24374 | 2476 | 22.3% | 19.3% | ollama: 50 |
| note | 15198 | 2850 | 15.0% | 21.1% | ollama: 50 |

Most request time: **category** (21.9%). Most tokens: **date** (22.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=888083 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c17b31265d20`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
