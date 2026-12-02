# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+49.4 points**: net repair 97.6% vs 48.2% on 50 rows (57 messy, 85 problems), preset `medium`. Generated 2026-12-02T04:20:16+00:00.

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
| Net repair | 48.2% | **97.6%** (+49.4) |
| Problems fixed | 58 / 85 | 83 / 85 |
| Clean cells broken | 17 | 0 |
| Cells exactly right (reference) | 82.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 16 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 86 |
| Request seconds (including failures) | 76.5 | 142.9 |
| Requests | 12 | 181 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 25.0 | 33.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 90.0%, vendor 27.3%, amount 73.3%, category 70.0%, note 55.6%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 93.3%, category 100.0%, note 88.9%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 181 |
| Errors | 0 | 0 |
| Prompt tokens | 17506 | 79465 |
| Completion tokens | 6711 | 12299 |
| Avg gateway latency (ms) | 6344 | 754 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.4 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.2 | 8 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 42 | 6.1 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 8 | 8 | 6.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.3 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.5% | 2.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3997 | 848 | 5.3% | 4.5% | ollama: 4 |
| sweep-again | 3863 | 640 | 4.9% | 3.7% | ollama: 5 |
| amount | 6958 | 1055 | 8.7% | 6.3% | ollama: 10 |
| vendor-keep | 2868 | 819 | 4.0% | 4.3% | ollama: 3 |
| vendor-fix | 3154 | 545 | 4.0% | 4.7% | ollama: 8 |
| category | 20500 | 2898 | 25.5% | 26.1% | ollama: 50 |
| date | 22786 | 2463 | 27.5% | 22.9% | ollama: 50 |
| note | 15167 | 2711 | 19.5% | 25.0% | ollama: 50 |

Most request time: **category** (26.1%). Most tokens: **date** (27.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=946618 PRESET=medium ROWS=50 make fight`. Messy file sha256 `0e7874153f76`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
