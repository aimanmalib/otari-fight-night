# Fight card: Otari Fight Night

**ablate-no-vendor-fix** beat the stock team by **+14.4 points**: net repair 82.2% vs 67.8% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T01:54:24+00:00.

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
| Net repair | 67.8% | **82.2%** (+14.4) |
| Problems fixed | 63 / 90 | 75 / 90 |
| Clean cells broken | 2 | 1 |
| Cells exactly right (reference) | 88.4% | 93.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 23 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 71 |
| Request seconds (including failures) | 81.5 | 123.2 |
| Requests | 13 | 131 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 35.1 | 28.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.6%, vendor 27.8%, amount 100.0%, category 60.9%, note 87.5%

Repair rate per column, yours: date 95.7%, vendor 22.2%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 131 |
| Errors | 0 | 0 |
| Prompt tokens | 18877 | 59059 |
| Completion tokens | 7180 | 11101 |
| Avg gateway latency (ms) | 6233 | 905 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.9 | 7 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.1 | 14 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.6 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.2 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.5 | 1 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 187 | 1.3% | 2.0% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 773 | 7.2% | 4.8% | ollama: 4 |
| sweep-again | 3901 | 650 | 6.5% | 4.1% | ollama: 5 |
| amount | 6996 | 1057 | 11.5% | 7.0% | ollama: 10 |
| vendor-keep | 2563 | 683 | 4.6% | 4.2% | ollama: 3 |
| category | 20555 | 2987 | 33.6% | 30.5% | ollama: 50 |
| date | 4845 | 2049 | 9.8% | 19.0% | ollama: 5 |
| note | 15205 | 2715 | 25.5% | 28.3% | ollama: 50 |

Most request time: **category** (30.5%). Most tokens: **category** (33.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6095
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-vendor-fix.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `953982ef0aca`, stock `13571dac3037`.
