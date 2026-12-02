# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+43.4 points**: net repair 95.2% vs 51.8% on 50 rows (57 messy, 83 problems), preset `medium`. Generated 2026-12-02T08:37:03+00:00.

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
| Net repair | 51.8% | **95.2%** (+43.4) |
| Problems fixed | 46 / 83 | 80 / 83 |
| Clean cells broken | 3 | 1 |
| Cells exactly right (reference) | 84.0% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 1 | 15 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 48 | 81 |
| Request seconds (including failures) | 75.9 | 151.2 |
| Requests | 12 | 193 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 26.8 | 32.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 84.2%, vendor 19.0%, amount 100.0%, category 36.8%, note 54.5%

Repair rate per column, yours: date 94.7%, vendor 100.0%, amount 100.0%, category 100.0%, note 81.8%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 193 |
| Errors | 0 | 0 |
| Prompt tokens | 17497 | 83796 |
| Completion tokens | 6658 | 12822 |
| Avg gateway latency (ms) | 6282 | 743 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 7.1 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 5.9 | 6 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.4 | 9 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 30 | 4.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 20 | 20 | 17.2 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.5 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 31.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 344 | 640 | 1.0% | 4.7% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4012 | 698 | 4.9% | 3.9% | ollama: 4 |
| sweep-again | 3928 | 625 | 4.7% | 3.5% | ollama: 5 |
| amount | 7022 | 1067 | 8.4% | 6.0% | ollama: 10 |
| vendor-keep | 2039 | 565 | 2.7% | 2.9% | ollama: 2 |
| vendor-fix | 7894 | 1391 | 9.6% | 11.4% | ollama: 20 |
| category | 20535 | 2943 | 24.3% | 24.8% | ollama: 50 |
| date | 22827 | 2482 | 26.2% | 21.6% | ollama: 50 |
| note | 15195 | 2411 | 18.2% | 21.1% | ollama: 50 |

Most request time: **category** (24.8%). Most tokens: **date** (26.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=175734 PRESET=medium ROWS=50 make fight`. Messy file sha256 `9cf4ce3cb55c`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
