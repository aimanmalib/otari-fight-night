# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+34.8 points**: net repair 97.8% vs 63.0% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-25T23:01:08+00:00.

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
| Net repair | 63.0% | **97.8%** (+34.8) |
| Problems fixed | 62 / 92 | 90 / 92 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 86.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 95 |
| Request seconds (including failures) | 83.2 | 139.3 |
| Requests | 12 | 142 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.6 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 33.3%, amount 100.0%, category 55.2%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 142 |
| Errors | 0 | 0 |
| Prompt tokens | 17376 | 63685 |
| Completion tokens | 7400 | 12477 |
| Avg gateway latency (ms) | 6895 | 940 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.6 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.2 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.8 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.6% | 2.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3994 | 833 | 6.3% | 4.8% | ollama: 4 |
| sweep-again | 3911 | 760 | 6.1% | 4.4% | ollama: 5 |
| amount | 7006 | 1053 | 10.6% | 6.7% | ollama: 10 |
| vendor-keep | 2543 | 744 | 4.3% | 4.2% | ollama: 3 |
| vendor-fix | 5523 | 974 | 8.5% | 8.5% | ollama: 14 |
| category | 20528 | 2930 | 30.8% | 26.4% | ollama: 50 |
| date | 4818 | 2081 | 9.1% | 17.0% | ollama: 5 |
| note | 15190 | 2782 | 23.6% | 25.5% | ollama: 50 |

Most request time: **category** (26.4%). Most tokens: **category** (30.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
