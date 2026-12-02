# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+48.9 points**: net repair 95.6% vs 46.7% on 50 rows (65 messy, 90 problems), preset `medium`. Generated 2026-12-02T17:25:20+00:00.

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
| Net repair | 46.7% | **95.6%** (+48.9) |
| Problems fixed | 54 / 90 | 86 / 90 |
| Clean cells broken | 12 | 0 |
| Cells exactly right (reference) | 81.2% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 7 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 50 | 41 |
| Request seconds (including failures) | 90.8 | 208.2 |
| Requests | 13 | 315 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 24.2 | 49.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 10.5%, amount 88.9%, category 45.5%, note 71.4%

Repair rate per column, yours: date 100.0%, vendor 89.5%, amount 100.0%, category 95.5%, note 85.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 315 |
| Errors | 0 | 0 |
| Prompt tokens | 19007 | 117152 |
| Completion tokens | 8104 | 15859 |
| Avg gateway latency (ms) | 6946 | 620 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 5 | 5 | 4.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 60 | 60 | 47.5 | 0 | 0 |
| amount | qwen2.5:3b | 50 | 50 | 22.3 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 34 | 34 | 19.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 33.5 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 888 | 345 | 0.9% | 2.1% | ollama: 5 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 18785 | 3829 | 17.0% | 22.8% | ollama: 60 |
| amount | 23493 | 1476 | 18.8% | 10.7% | ollama: 50 |
| vendor-keep | 7663 | 1404 | 6.8% | 9.5% | ollama: 34 |
| vendor-fix | 6288 | 1093 | 5.5% | 6.4% | ollama: 16 |
| category | 20503 | 2607 | 17.4% | 16.1% | ollama: 50 |
| date | 24350 | 2468 | 20.2% | 15.6% | ollama: 50 |
| note | 15182 | 2637 | 13.4% | 16.8% | ollama: 50 |

Most request time: **sweep** (22.8%). Most tokens: **date** (20.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=230155 PRESET=medium ROWS=50 make fight`. Messy file sha256 `a3a5f3fd24e8`. Team file sha256 `d4c5d4764f77`, stock `13571dac3037`.
