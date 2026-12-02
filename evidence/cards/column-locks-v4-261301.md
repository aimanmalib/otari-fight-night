# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+37.6 points**: net repair 100.0% vs 62.4% on 50 rows (57 messy, 85 problems), preset `medium`. Generated 2026-12-02T04:24:12+00:00.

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
| Net repair | 62.4% | **100.0%** (+37.6) |
| Problems fixed | 57 / 85 | 85 / 85 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 87.2% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 15 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 40 | 93 |
| Request seconds (including failures) | 77.4 | 148.8 |
| Requests | 12 | 185 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.3 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 72.0%, vendor 42.9%, amount 94.7%, category 45.5%, note 100.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 185 |
| Errors | 0 | 0 |
| Prompt tokens | 17558 | 80957 |
| Completion tokens | 6586 | 12551 |
| Avg gateway latency (ms) | 6414 | 767 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.4 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.0 | 1 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 38 | 5.5 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.7 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.5% | 2.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4033 | 833 | 5.2% | 4.3% | ollama: 4 |
| sweep-again | 3887 | 745 | 5.0% | 4.0% | ollama: 5 |
| amount | 6982 | 1057 | 8.6% | 6.2% | ollama: 10 |
| vendor-keep | 2653 | 723 | 3.6% | 3.7% | ollama: 3 |
| vendor-fix | 4727 | 833 | 5.9% | 7.2% | ollama: 12 |
| category | 20522 | 2881 | 25.0% | 25.3% | ollama: 50 |
| date | 22804 | 2477 | 27.0% | 22.3% | ollama: 50 |
| note | 15177 | 2682 | 19.1% | 24.5% | ollama: 50 |

Most request time: **category** (25.3%). Most tokens: **date** (27.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=261301 PRESET=medium ROWS=50 make fight`. Messy file sha256 `b4c3273d0f20`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
