# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+23.6 points**: net repair 97.2% vs 73.6% on 50 rows (57 messy, 106 problems), preset `medium`. Generated 2026-11-26T00:23:18+00:00.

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
| Net repair | 73.6% | **97.2%** (+23.6) |
| Problems fixed | 79 / 106 | 103 / 106 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 86.8% | 98.8% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 16 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 33 | 79 |
| Request seconds (including failures) | 73.7 | 135.8 |
| Requests | 12 | 148 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 38.1 | 33.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 89.3%, vendor 57.1%, amount 88.9%, category 70.0%, note 55.6%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 148 |
| Errors | 0 | 0 |
| Prompt tokens | 17557 | 65949 |
| Completion tokens | 6555 | 12042 |
| Avg gateway latency (ms) | 6104 | 882 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 5.6 | 9 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.6 | 7 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 29 | 4.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 21 | 21 | 17.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.2 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 48 | 0.3% | 0.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4035 | 683 | 6.0% | 4.1% | ollama: 4 |
| sweep-again | 3899 | 655 | 5.8% | 4.1% | ollama: 5 |
| amount | 6994 | 1066 | 10.3% | 6.6% | ollama: 10 |
| vendor-keep | 2006 | 552 | 3.3% | 3.1% | ollama: 2 |
| vendor-fix | 8275 | 1460 | 12.5% | 13.0% | ollama: 21 |
| category | 20561 | 2780 | 29.9% | 25.9% | ollama: 50 |
| date | 4809 | 2030 | 8.8% | 16.9% | ollama: 5 |
| note | 15194 | 2768 | 23.0% | 25.7% | ollama: 50 |

Most request time: **category** (25.9%). Most tokens: **category** (29.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=4419 PRESET=medium ROWS=50 make fight`. Messy file sha256 `316267b611aa`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
