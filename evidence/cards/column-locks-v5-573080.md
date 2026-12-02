# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+41.3 points**: net repair 98.8% vs 57.5% on 50 rows (61 messy, 80 problems), preset `medium`. Generated 2026-12-02T11:28:51+00:00.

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
| Net repair | 57.5% | **98.8%** (+41.3) |
| Problems fixed | 50 / 80 | 79 / 80 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 86.4% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 90 |
| Request seconds (including failures) | 94.8 | 164.4 |
| Requests | 13 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.8 | 33.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.5%, vendor 37.5%, amount 86.7%, category 20.0%, note 62.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 18802 | 104343 |
| Completion tokens | 8412 | 13870 |
| Avg gateway latency (ms) | 7257 | 590 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 2.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 6.8 | 2 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 35 | 35 | 15.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.6 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.0 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 363 | 226 | 0.5% | 1.6% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4215 | 833 | 4.3% | 4.1% | ollama: 4 |
| sweep-again | 3908 | 760 | 3.9% | 3.8% | ollama: 5 |
| amount | 23520 | 1502 | 21.2% | 10.3% | ollama: 50 |
| vendor-keep | 7898 | 1545 | 8.0% | 9.3% | ollama: 35 |
| vendor-fix | 5911 | 1029 | 5.9% | 7.7% | ollama: 15 |
| category | 20523 | 2959 | 19.9% | 23.1% | ollama: 50 |
| date | 22812 | 2469 | 21.4% | 19.6% | ollama: 50 |
| note | 15193 | 2547 | 15.0% | 20.5% | ollama: 50 |

Most request time: **category** (23.1%). Most tokens: **date** (21.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=573080 PRESET=medium ROWS=50 make fight`. Messy file sha256 `cc02d08e4f62`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
