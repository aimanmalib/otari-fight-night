# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+23.0 points**: net repair 87.4% vs 64.4% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-25T19:20:08+00:00.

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
| Net repair | 64.4% | **87.4%** (+23.0) |
| Problems fixed | 64 / 87 | 78 / 87 |
| Clean cells broken | 8 | 2 |
| Cells exactly right (reference) | 87.8% | 95.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 29 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 49 | 68 |
| Request seconds (including failures) | 76.8 | 82.9 |
| Requests | 13 | 36 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 33.4 | 29.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 63.6%, note 87.5%

Repair rate per column, yours: date 100.0%, vendor 78.6%, amount 89.5%, category 90.9%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 36 |
| Errors | 0 | 0 |
| Prompt tokens | 19019 | 31413 |
| Completion tokens | 6823 | 8494 |
| Avg gateway latency (ms) | 5838 | 2265 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 3 | 60 | 5.1 | 16 | 0 |
| sweep-again | qwen2.5:1.5b | 4 | 50 | 5.2 | 9 | 0 |
| amount | qwen2.5:1.5b | 3 | 50 | 7.8 | 1 | 0 |
| vendor | qwen2.5:1.5b | 5 | 50 | 7.2 | 1 | 0 |
| category | qwen2.5:3b | 10 | 50 | 24.0 | 0 | 0 |
| date | qwen2.5:3b | 3 | 50 | 22.3 | 1 | 0 |
| note | qwen2.5:1.5b | 5 | 50 | 6.5 | 1 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 419 | 2.4% | 5.7% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4070 | 621 | 11.8% | 6.2% | ollama: 3 |
| sweep-again | 3697 | 623 | 10.8% | 6.3% | ollama: 4 |
| amount | 4107 | 1012 | 12.8% | 9.3% | ollama: 3 |
| vendor | 4536 | 909 | 13.6% | 8.7% | ollama: 5 |
| category | 6367 | 2104 | 21.2% | 29.0% | ollama: 10 |
| date | 4013 | 1987 | 15.0% | 26.9% | ollama: 3 |
| note | 4079 | 819 | 12.3% | 7.9% | ollama: 5 |

Most request time: **category** (29.0%). Most tokens: **category** (21.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6658
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `aea5f3c254cc`, stock `13571dac3037`.
