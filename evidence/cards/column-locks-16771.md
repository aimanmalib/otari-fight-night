# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+36.0 points**: net repair 89.9% vs 53.9% on 50 rows (66 messy, 89 problems), preset `medium`. Generated 2026-11-25T19:23:15+00:00.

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
| Net repair | 53.9% | **89.9%** (+36.0) |
| Problems fixed | 58 / 89 | 82 / 89 |
| Clean cells broken | 10 | 2 |
| Cells exactly right (reference) | 83.9% | 96.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 93 |
| Request seconds (including failures) | 77.8 | 94.3 |
| Requests | 13 | 43 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.9 | 30.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.6%, vendor 31.6%, amount 100.0%, category 47.8%, note 66.7%

Repair rate per column, yours: date 100.0%, vendor 84.2%, amount 94.4%, category 95.7%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 43 |
| Errors | 0 | 0 |
| Prompt tokens | 18975 | 32570 |
| Completion tokens | 6973 | 9606 |
| Avg gateway latency (ms) | 5949 | 2157 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 10 | 10 | 12.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 3 | 56 | 6.2 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 4 | 50 | 6.1 | 0 | 0 |
| amount | qwen2.5:1.5b | 3 | 50 | 8.1 | 0 | 0 |
| vendor | qwen2.5:1.5b | 5 | 50 | 7.4 | 0 | 0 |
| category | qwen2.5:3b | 10 | 50 | 24.1 | 0 | 0 |
| date | qwen2.5:3b | 3 | 50 | 22.8 | 0 | 0 |
| note | qwen2.5:1.5b | 5 | 50 | 6.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 1761 | 1115 | 6.8% | 13.6% | ollama: 10 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3861 | 786 | 11.0% | 6.6% | ollama: 3 |
| sweep-again | 3717 | 758 | 10.6% | 6.5% | ollama: 4 |
| amount | 4129 | 1051 | 12.3% | 8.6% | ollama: 3 |
| vendor | 4572 | 931 | 13.0% | 7.9% | ollama: 5 |
| category | 6398 | 2093 | 20.1% | 25.5% | ollama: 10 |
| date | 4034 | 2030 | 14.4% | 24.2% | ollama: 3 |
| note | 4098 | 842 | 11.7% | 7.2% | ollama: 5 |

Most request time: **category** (25.5%). Most tokens: **category** (20.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6658
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=16771 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1a071d97408f`. Team file sha256 `aea5f3c254cc`, stock `13571dac3037`.
