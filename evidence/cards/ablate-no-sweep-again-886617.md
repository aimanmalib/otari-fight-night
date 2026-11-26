# Fight card: Otari Fight Night

**ablate-no-sweep-again** beat the stock team by **+42.6 points**: net repair 94.3% vs 51.7% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T01:18:15+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-sweep-again.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 51.7% | **94.3%** (+42.6) |
| Problems fixed | 63 / 87 | 82 / 87 |
| Clean cells broken | 18 | 0 |
| Cells exactly right (reference) | 83.8% | 96.8% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 15 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 33 | 31 |
| Request seconds (including failures) | 84.1 | 134.8 |
| Requests | 14 | 143 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 26.8 | 32.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 94.7%, category 63.6%, note 87.5%

Repair rate per column, yours: date 95.8%, vendor 85.7%, amount 94.7%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 143 |
| Errors | 0 | 0 |
| Prompt tokens | 19937 | 62095 |
| Completion tokens | 7448 | 11591 |
| Avg gateway latency (ms) | 5971 | 886 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.0 | 14 | 0 |
| amount | qwen2.5:1.5b | 11 | 51 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 7.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.7 | 1 | 0 |
| category | qwen2.5:3b | 51 | 51 | 37.7 | 0 | 0 |
| date | qwen2.5:3b | 6 | 51 | 24.3 | 0 | 0 |
| note | qwen2.5:3b | 51 | 51 | 35.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 379 | 1.3% | 3.2% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 668 | 6.7% | 3.7% | ollama: 4 |
| amount | 7468 | 1076 | 11.6% | 6.7% | ollama: 11 |
| vendor-keep | 2604 | 713 | 4.5% | 5.2% | ollama: 3 |
| vendor-fix | 5519 | 851 | 8.6% | 8.7% | ollama: 14 |
| category | 20931 | 2986 | 32.5% | 27.9% | ollama: 51 |
| date | 5263 | 2084 | 10.0% | 18.0% | ollama: 6 |
| note | 15490 | 2834 | 24.9% | 26.6% | ollama: 51 |

Most request time: **category** (27.9%). Most tokens: **category** (32.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-sweep-again.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `dc5db51a8a43`, stock `13571dac3037`.
