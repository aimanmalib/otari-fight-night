# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+39.8 points**: net repair 95.2% vs 55.4% on 50 rows (58 messy, 83 problems), preset `medium`. Generated 2026-12-02T17:16:05+00:00.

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
| Net repair | 55.4% | **95.2%** (+39.8) |
| Problems fixed | 52 / 83 | 79 / 83 |
| Clean cells broken | 6 | 0 |
| Cells exactly right (reference) | 85.2% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 91 |
| Request seconds (including failures) | 72.2 | 161.1 |
| Requests | 12 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.7 | 32.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 72.7%, vendor 30.0%, amount 100.0%, category 65.0%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 95.0%, amount 100.0%, category 95.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 17421 | 106306 |
| Completion tokens | 6289 | 13807 |
| Avg gateway latency (ms) | 5983 | 582 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 1.1 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.5 | 3 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.5 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.6 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 33 | 33 | 14.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 14.2 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 34.8 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 348 | 81 | 0.4% | 0.7% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4211 | 803 | 4.2% | 4.0% | ollama: 4 |
| sweep-again | 4119 | 760 | 4.1% | 4.0% | ollama: 5 |
| amount | 23489 | 1536 | 20.8% | 10.3% | ollama: 50 |
| vendor-keep | 7431 | 1488 | 7.4% | 8.9% | ollama: 33 |
| vendor-fix | 6695 | 1167 | 6.5% | 8.8% | ollama: 17 |
| category | 20503 | 2762 | 19.4% | 21.6% | ollama: 50 |
| date | 24340 | 2470 | 22.3% | 20.1% | ollama: 50 |
| note | 15170 | 2740 | 14.9% | 21.6% | ollama: 50 |

Most request time: **category** (21.6%). Most tokens: **date** (22.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=104166 PRESET=medium ROWS=50 make fight`. Messy file sha256 `db267e85db19`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
