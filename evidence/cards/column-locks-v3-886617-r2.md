# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+36.8 points**: net repair 97.7% vs 60.9% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-28T12:25:27+00:00.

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
| Team file | `teams/stock.yml` | `teams/column-locks-v3.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 60.9% | **97.7%** (+36.8) |
| Problems fixed | 61 / 87 | 85 / 87 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 85.9% | 99.2% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 6 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 51 | 88 |
| Request seconds (including failures) | 81.8 | 153.5 |
| Requests | 13 | 144 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 31.6 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 79.2%, vendor 21.4%, amount 100.0%, category 59.1%, note 87.5%

Repair rate per column, yours: date 100.0%, vendor 92.9%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 144 |
| Errors | 0 | 0 |
| Prompt tokens | 19015 | 64808 |
| Completion tokens | 6684 | 12396 |
| Avg gateway latency (ms) | 6189 | 974 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 5.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 7.4 | 4 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 6.7 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 11.6 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 6.6 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 14.2 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 40.3 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 24.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 37.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.2% | 3.5% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4472 | 848 | 6.9% | 4.8% | ollama: 4 |
| sweep-again | 4207 | 760 | 6.4% | 4.4% | ollama: 5 |
| amount | 6998 | 1053 | 10.4% | 7.6% | ollama: 10 |
| vendor-keep | 2544 | 769 | 4.3% | 4.3% | ollama: 3 |
| vendor-fix | 5523 | 856 | 8.3% | 9.2% | ollama: 14 |
| category | 20523 | 2936 | 30.4% | 26.2% | ollama: 50 |
| date | 4808 | 2034 | 8.9% | 15.9% | ollama: 5 |
| note | 15189 | 2731 | 23.2% | 24.1% | ollama: 50 |

Most request time: **category** (26.2%). Most tokens: **category** (30.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7426
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/column-locks-v3.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `a0837c4fb13f`, stock `13571dac3037`.
