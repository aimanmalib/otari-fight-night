# Fight card: Otari Fight Night

**ablate-no-vendor-split** beat the stock team by **+34.5 points**: net repair 96.7% vs 62.2% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T01:43:34+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-vendor-split.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 62.2% | **96.7%** (+34.5) |
| Problems fixed | 58 / 90 | 89 / 90 |
| Clean cells broken | 2 | 2 |
| Cells exactly right (reference) | 85.2% | 98.8% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 12 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 80 |
| Request seconds (including failures) | 78.0 | 162.9 |
| Requests | 13 | 178 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.2 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.3%, vendor 27.8%, amount 100.0%, category 43.5%, note 87.5%

Repair rate per column, yours: date 95.7%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 178 |
| Errors | 0 | 0 |
| Prompt tokens | 18931 | 76090 |
| Completion tokens | 6896 | 14084 |
| Avg gateway latency (ms) | 5960 | 878 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.9 | 7 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.1 | 5 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 50 | 50 | 42.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.1 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 24.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 187 | 1.0% | 1.5% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 773 | 5.6% | 3.6% | ollama: 4 |
| sweep-again | 3901 | 785 | 5.2% | 3.8% | ollama: 5 |
| amount | 6996 | 1057 | 8.9% | 5.4% | ollama: 10 |
| vendor-fix | 19658 | 3471 | 25.6% | 26.2% | ollama: 50 |
| category | 20533 | 2938 | 26.0% | 22.8% | ollama: 50 |
| date | 4823 | 2090 | 7.7% | 14.7% | ollama: 5 |
| note | 15185 | 2783 | 19.9% | 22.1% | ollama: 50 |

Most request time: **vendor-fix** (26.2%). Most tokens: **category** (26.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6658
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-vendor-split.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `2a0a12e88a20`, stock `13571dac3037`.
