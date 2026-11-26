# Fight card: Otari Fight Night

**ablate-no-vendor-fix** beat the stock team by **+24.2 points**: net repair 78.2% vs 54.0% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T01:50:57+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-vendor-fix.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 54.0% | **78.2%** (+24.2) |
| Problems fixed | 63 / 87 | 69 / 87 |
| Clean cells broken | 16 | 1 |
| Cells exactly right (reference) | 84.6% | 92.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 27 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 70 |
| Request seconds (including failures) | 75.4 | 125.9 |
| Requests | 13 | 130 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.0 | 26.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 21.4%, amount 100.0%, category 63.6%, note 87.5%

Repair rate per column, yours: date 95.8%, vendor 7.1%, amount 84.2%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 130 |
| Errors | 0 | 0 |
| Prompt tokens | 19028 | 58912 |
| Completion tokens | 6632 | 11266 |
| Avg gateway latency (ms) | 5766 | 934 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 4.3 | 24 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 6.0 | 2 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.4 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 419 | 1.4% | 3.8% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 548 | 6.9% | 3.4% | ollama: 4 |
| sweep-again | 3960 | 730 | 6.7% | 4.8% | ollama: 5 |
| amount | 6997 | 1048 | 11.5% | 7.0% | ollama: 10 |
| vendor-keep | 2539 | 693 | 4.6% | 4.3% | ollama: 3 |
| category | 20548 | 2960 | 33.5% | 29.7% | ollama: 50 |
| date | 4834 | 2034 | 9.8% | 18.5% | ollama: 5 |
| note | 15214 | 2834 | 25.7% | 28.6% | ollama: 50 |

Most request time: **category** (29.7%). Most tokens: **category** (33.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6095
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-vendor-fix.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `953982ef0aca`, stock `13571dac3037`.
