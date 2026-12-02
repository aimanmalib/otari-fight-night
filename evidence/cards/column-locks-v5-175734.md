# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+45.8 points**: net repair 96.4% vs 50.6% on 50 rows (57 messy, 83 problems), preset `medium`. Generated 2026-12-02T09:01:12+00:00.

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
| Net repair | 50.6% | **96.4%** (+45.8) |
| Problems fixed | 46 / 83 | 80 / 83 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 83.6% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 0 | 16 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 40 | 81 |
| Request seconds (including failures) | 75.8 | 168.6 |
| Requests | 12 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 26.2 | 33.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.9%, vendor 23.8%, amount 100.0%, category 36.8%, note 54.5%

Repair rate per column, yours: date 94.7%, vendor 100.0%, amount 100.0%, category 100.0%, note 81.8%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 17497 | 105057 |
| Completion tokens | 6693 | 14094 |
| Avg gateway latency (ms) | 6221 | 601 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 6.9 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 5.3 | 7 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.0 | 9 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 15.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 30 | 30 | 15.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 20 | 20 | 17.4 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.3 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 32.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 344 | 640 | 0.8% | 4.1% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4012 | 683 | 3.9% | 3.1% | ollama: 4 |
| sweep-again | 3928 | 625 | 3.8% | 3.0% | ollama: 5 |
| amount | 23540 | 1366 | 20.9% | 9.5% | ollama: 50 |
| vendor-keep | 6770 | 1498 | 6.9% | 9.3% | ollama: 30 |
| vendor-fix | 7894 | 1391 | 7.8% | 10.3% | ollama: 20 |
| category | 20539 | 2938 | 19.7% | 22.2% | ollama: 50 |
| date | 22831 | 2482 | 21.2% | 19.4% | ollama: 50 |
| note | 15199 | 2471 | 14.8% | 19.1% | ollama: 50 |

Most request time: **category** (22.2%). Most tokens: **date** (21.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=175734 PRESET=medium ROWS=50 make fight`. Messy file sha256 `9cf4ce3cb55c`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
