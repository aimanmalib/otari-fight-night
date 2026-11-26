# Fight card: Otari Fight Night

**ablate-no-category** beat the stock team by **+16.7 points**: net repair 70.0% vs 53.3% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T02:03:48+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-category.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 53.3% | **70.0%** (+16.7) |
| Problems fixed | 55 / 90 | 65 / 90 |
| Clean cells broken | 7 | 2 |
| Cells exactly right (reference) | 83.2% | 89.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 16 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 33 | 77 |
| Request seconds (including failures) | 78.8 | 98.5 |
| Requests | 13 | 95 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.6 | 24.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 69.6%, vendor 27.8%, amount 100.0%, category 39.1%, note 87.5%

Repair rate per column, yours: date 95.7%, vendor 100.0%, amount 94.4%, category 0.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 95 |
| Errors | 0 | 0 |
| Prompt tokens | 18960 | 44001 |
| Completion tokens | 6947 | 9245 |
| Avg gateway latency (ms) | 6027 | 1003 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.8 | 7 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.7 | 8 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.5 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.0 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 12.0 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 167 | 1.7% | 2.2% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 773 | 9.5% | 5.9% | ollama: 4 |
| sweep-again | 3901 | 740 | 8.7% | 5.8% | ollama: 5 |
| amount | 6996 | 1057 | 15.1% | 8.6% | ollama: 10 |
| vendor-keep | 2563 | 664 | 6.1% | 5.0% | ollama: 3 |
| vendor-fix | 5511 | 963 | 12.2% | 12.2% | ollama: 14 |
| date | 4837 | 2090 | 13.0% | 24.2% | ollama: 5 |
| note | 15199 | 2791 | 33.8% | 36.0% | ollama: 50 |

Most request time: **note** (36.0%). Most tokens: **note** (33.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 5944
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-category.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `87ee1bf65e47`, stock `13571dac3037`.
