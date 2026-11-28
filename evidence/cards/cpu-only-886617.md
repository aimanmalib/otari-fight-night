# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+88.5 points**: net repair 95.4% vs 6.9% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-28T15:17:16+00:00.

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
| Net repair | 6.9% | **95.4%** (+88.5) |
| Problems fixed | 21 / 87 | 83 / 87 |
| Clean cells broken | 15 | 0 |
| Cells exactly right (reference) | 65.3% | 96.8% |
| Duplicates kept | 4 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 85 | 26 |
| Failed requests (timeouts, gateway errors) | 8 | 0 |
| Real rows a model tried to delete (refused) | 12 | 70 |
| Request seconds (including failures) | 1417.8 | 2147.7 |
| Requests | 13 | 147 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 3.6 | 32.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 33.3%, vendor 7.1%, amount 42.1%, category 18.2%, note 0.0%

Repair rate per column, yours: date 87.5%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 147 |
| Errors | 0 | 0 |
| Prompt tokens | 19024 | 65904 |
| Completion tokens | 6785 | 11971 |
| Avg gateway latency (ms) | 117684 | 14571 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 60.9 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 105.7 | 24 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 54 | 103.7 | 2 | 0 |
| amount | qwen2.5:1.5b | 11 | 51 | 142.4 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 38 | 96.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 168.0 | 0 | 0 |
| category | qwen2.5:3b | 51 | 51 | 563.5 | 0 | 0 |
| date | qwen2.5:3b | 6 | 51 | 424.3 | 0 | 0 |
| note | qwen2.5:3b | 51 | 51 | 482.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.2% | 2.8% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 518 | 6.2% | 4.9% | ollama: 4 |
| sweep-again | 4134 | 775 | 6.3% | 4.8% | ollama: 5 |
| amount | 7467 | 1077 | 11.0% | 6.6% | ollama: 11 |
| vendor-keep | 2662 | 729 | 4.4% | 4.5% | ollama: 3 |
| vendor-fix | 5126 | 867 | 7.7% | 7.8% | ollama: 13 |
| category | 20934 | 3025 | 30.8% | 26.2% | ollama: 51 |
| date | 5265 | 2081 | 9.4% | 19.8% | ollama: 6 |
| note | 15496 | 2490 | 23.1% | 22.5% | ollama: 51 |

Most request time: **category** (26.2%). Most tokens: **category** (30.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
