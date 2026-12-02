# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+47.3 points**: net repair 100.0% vs 52.7% on 50 rows (57 messy, 93 problems), preset `medium`. Generated 2026-12-02T16:55:10+00:00.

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
| Net repair | 52.7% | **100.0%** (+47.3) |
| Problems fixed | 50 / 93 | 93 / 93 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 82.4% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 55 | 95 |
| Request seconds (including failures) | 77.0 | 166.0 |
| Requests | 12 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.3 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 76.5%, vendor 31.6%, amount 90.9%, category 31.0%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 17416 | 105692 |
| Completion tokens | 6284 | 14146 |
| Avg gateway latency (ms) | 6376 | 601 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 4.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.9 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 38 | 38 | 18.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.2 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.1 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 362 | 366 | 0.6% | 2.6% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4191 | 833 | 4.2% | 4.2% | ollama: 4 |
| sweep-again | 4162 | 760 | 4.1% | 3.9% | ollama: 5 |
| amount | 23532 | 1387 | 20.8% | 9.6% | ollama: 50 |
| vendor-keep | 8599 | 1947 | 8.8% | 11.0% | ollama: 38 |
| vendor-fix | 4731 | 830 | 4.6% | 6.1% | ollama: 12 |
| category | 20548 | 2771 | 19.5% | 21.2% | ollama: 50 |
| date | 24378 | 2489 | 22.4% | 20.1% | ollama: 50 |
| note | 15189 | 2763 | 15.0% | 21.4% | ollama: 50 |

Most request time: **note** (21.4%). Most tokens: **date** (22.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=4242 PRESET=medium ROWS=50 make fight`. Messy file sha256 `8be9c6cd28d0`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
