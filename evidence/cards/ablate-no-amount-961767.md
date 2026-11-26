# Fight card: Otari Fight Night

**ablate-no-amount** beat the stock team by **+17.8 points**: net repair 80.0% vs 62.2% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T01:32:07+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-amount.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 62.2% | **80.0%** (+17.8) |
| Problems fixed | 58 / 90 | 72 / 90 |
| Clean cells broken | 2 | 0 |
| Cells exactly right (reference) | 85.2% | 92.8% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 23 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 71 |
| Request seconds (including failures) | 77.5 | 126.9 |
| Requests | 13 | 135 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.2 | 27.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.6%, vendor 22.2%, amount 100.0%, category 43.5%, note 87.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 0.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 135 |
| Errors | 0 | 0 |
| Prompt tokens | 18932 | 57526 |
| Completion tokens | 6842 | 11092 |
| Avg gateway latency (ms) | 5924 | 906 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.5 | 11 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.5 | 11 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.2 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.0 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 187 | 1.3% | 1.9% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 728 | 7.3% | 4.3% | ollama: 4 |
| sweep-again | 3901 | 695 | 6.7% | 4.3% | ollama: 5 |
| vendor-keep | 2565 | 664 | 4.7% | 4.1% | ollama: 3 |
| vendor-fix | 5513 | 965 | 9.4% | 9.3% | ollama: 14 |
| category | 20537 | 2953 | 34.2% | 29.2% | ollama: 50 |
| date | 4827 | 2049 | 10.0% | 18.4% | ollama: 5 |
| note | 15189 | 2851 | 26.3% | 28.4% | ollama: 50 |

Most request time: **category** (29.2%). Most tokens: **category** (34.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6136
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-amount.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `9f4a4ee9d33b`, stock `13571dac3037`.
