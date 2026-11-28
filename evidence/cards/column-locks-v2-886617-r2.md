# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+43.7 points**: net repair 97.7% vs 54.0% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-27T07:42:51+00:00.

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
| Net repair | 54.0% | **97.7%** (+43.7) |
| Problems fixed | 64 / 87 | 85 / 87 |
| Clean cells broken | 17 | 0 |
| Cells exactly right (reference) | 84.6% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 15 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 47 | 81 |
| Request seconds (including failures) | 116.8 | 239.1 |
| Requests | 14 | 144 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.0 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 63.6%, note 87.5%

Repair rate per column, yours: date 100.0%, vendor 92.9%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 144 |
| Errors | 0 | 0 |
| Prompt tokens | 19934 | 64367 |
| Completion tokens | 6769 | 12079 |
| Avg gateway latency (ms) | 8259 | 1571 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 7.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 10.9 | 13 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 11.9 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 18.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 10.0 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 18.8 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 67.0 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 35.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 58.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.2% | 3.2% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 683 | 6.5% | 4.5% | ollama: 4 |
| sweep-again | 3962 | 760 | 6.2% | 5.0% | ollama: 5 |
| amount | 6998 | 1053 | 10.5% | 7.6% | ollama: 10 |
| vendor-keep | 2544 | 694 | 4.2% | 4.2% | ollama: 3 |
| vendor-fix | 5523 | 856 | 8.3% | 7.9% | ollama: 14 |
| category | 20523 | 2942 | 30.7% | 28.0% | ollama: 50 |
| date | 4808 | 2034 | 9.0% | 15.0% | ollama: 5 |
| note | 15189 | 2648 | 23.3% | 24.6% | ollama: 50 |

Most request time: **category** (28.0%). Most tokens: **category** (30.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
