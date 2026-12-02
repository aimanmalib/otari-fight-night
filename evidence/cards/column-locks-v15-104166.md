# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+31.3 points**: net repair 95.2% vs 63.9% on 50 rows (58 messy, 83 problems), preset `medium`. Generated 2026-12-02T17:40:06+00:00.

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
| Net repair | 63.9% | **95.2%** (+31.3) |
| Problems fixed | 54 / 83 | 79 / 83 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 88.0% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 16 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 44 |
| Request seconds (including failures) | 71.7 | 209.8 |
| Requests | 12 | 308 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 33.1 | 49.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 77.3%, vendor 40.0%, amount 100.0%, category 60.0%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 95.0%, amount 100.0%, category 95.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 308 |
| Errors | 0 | 0 |
| Prompt tokens | 17435 | 115499 |
| Completion tokens | 6401 | 16166 |
| Avg gateway latency (ms) | 5943 | 641 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 2.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 56 | 56 | 43.7 | 0 | 0 |
| amount | qwen2.5:3b | 50 | 50 | 22.6 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 33 | 33 | 22.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 14.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 348 | 221 | 0.4% | 1.2% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 17523 | 3560 | 16.0% | 20.8% | ollama: 56 |
| amount | 23489 | 1480 | 19.0% | 10.8% | ollama: 50 |
| vendor-keep | 7431 | 1712 | 6.9% | 10.6% | ollama: 33 |
| vendor-fix | 6695 | 1167 | 6.0% | 6.8% | ollama: 17 |
| category | 20503 | 2800 | 17.7% | 17.0% | ollama: 50 |
| date | 24340 | 2470 | 20.4% | 15.6% | ollama: 50 |
| note | 15170 | 2756 | 13.6% | 17.1% | ollama: 50 |

Most request time: **sweep** (20.8%). Most tokens: **date** (20.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=104166 PRESET=medium ROWS=50 make fight`. Messy file sha256 `db267e85db19`. Team file sha256 `d4c5d4764f77`, stock `13571dac3037`.
