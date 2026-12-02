# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+45.2 points**: net repair 98.8% vs 53.6% on 50 rows (61 messy, 84 problems), preset `medium`. Generated 2026-12-02T09:18:20+00:00.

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
| Net repair | 53.6% | **98.8%** (+45.2) |
| Problems fixed | 61 / 84 | 83 / 84 |
| Clean cells broken | 16 | 0 |
| Cells exactly right (reference) | 82.3% | 99.6% |
| Duplicates kept | 2 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 6 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 37 | 87 |
| Request seconds (including failures) | 83.1 | 171.7 |
| Requests | 14 | 263 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.8 | 33.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.9%, vendor 35.3%, amount 100.0%, category 64.0%, note 80.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 80.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 263 |
| Errors | 0 | 0 |
| Prompt tokens | 19702 | 104625 |
| Completion tokens | 7052 | 14405 |
| Avg gateway latency (ms) | 5899 | 605 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 5.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.5 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.4 | 6 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 15.7 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 35 | 35 | 19.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.4 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 716 | 452 | 1.0% | 3.1% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4081 | 848 | 4.1% | 3.8% | ollama: 4 |
| sweep-again | 3903 | 670 | 3.8% | 3.2% | ollama: 5 |
| amount | 23518 | 1382 | 20.9% | 9.1% | ollama: 50 |
| vendor-keep | 7914 | 2097 | 8.4% | 11.3% | ollama: 35 |
| vendor-fix | 5916 | 1000 | 5.8% | 7.4% | ollama: 15 |
| category | 20551 | 2868 | 19.7% | 22.3% | ollama: 50 |
| date | 22826 | 2476 | 21.3% | 19.5% | ollama: 50 |
| note | 15200 | 2612 | 15.0% | 20.3% | ollama: 50 |

Most request time: **category** (22.3%). Most tokens: **date** (21.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=765637 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2b2961c9ae73`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
