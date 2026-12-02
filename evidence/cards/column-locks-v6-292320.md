# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+38.7 points**: net repair 96.8% vs 58.1% on 50 rows (59 messy, 93 problems), preset `medium`. Generated 2026-12-02T15:48:47+00:00.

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
| Net repair | 58.1% | **96.8%** (+38.7) |
| Problems fixed | 59 / 93 | 90 / 93 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 84.4% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 91 |
| Request seconds (including failures) | 79.6 | 170.4 |
| Requests | 12 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 30.1 | 33.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 100.0%, vendor 43.8%, amount 100.0%, category 25.0%, note 30.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 70.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 17778 | 105382 |
| Completion tokens | 6976 | 14871 |
| Avg gateway latency (ms) | 6592 | 618 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 1.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 58 | 7.0 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.4 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 39 | 39 | 24.1 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 11 | 11 | 8.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.6 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 181 | 153 | 0.3% | 1.0% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4339 | 863 | 4.3% | 4.1% | ollama: 4 |
| sweep-again | 4140 | 760 | 4.1% | 3.7% | ollama: 5 |
| amount | 23510 | 1479 | 20.8% | 9.6% | ollama: 50 |
| vendor-keep | 8803 | 2778 | 9.6% | 14.2% | ollama: 39 |
| vendor-fix | 4341 | 711 | 4.2% | 5.2% | ollama: 11 |
| category | 20525 | 2888 | 19.5% | 21.5% | ollama: 50 |
| date | 24359 | 2475 | 22.3% | 19.7% | ollama: 50 |
| note | 15184 | 2764 | 14.9% | 21.1% | ollama: 50 |

Most request time: **category** (21.5%). Most tokens: **date** (22.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=292320 PRESET=medium ROWS=50 make fight`. Messy file sha256 `6fb6e89c6a03`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
