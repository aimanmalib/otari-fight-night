# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+50.0 points**: net repair 98.9% vs 48.9% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T03:18:03+00:00.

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
| Net repair | 48.9% | **98.9%** (+50.0) |
| Problems fixed | 52 / 90 | 90 / 90 |
| Clean cells broken | 8 | 1 |
| Cells exactly right (reference) | 79.2% | 99.6% |
| Duplicates kept | 2 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 90 |
| Request seconds (including failures) | 79.4 | 138.1 |
| Requests | 13 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 25.3 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 56.5%, vendor 27.8%, amount 94.4%, category 47.8%, note 75.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 18932 | 64947 |
| Completion tokens | 6939 | 12295 |
| Avg gateway latency (ms) | 6073 | 917 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 6.9 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.2 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.3 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.6 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 177 | 1.2% | 1.7% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4468 | 863 | 6.9% | 5.0% | ollama: 4 |
| sweep-again | 4146 | 760 | 6.4% | 4.5% | ollama: 5 |
| amount | 6996 | 1057 | 10.4% | 6.5% | ollama: 10 |
| vendor-keep | 2563 | 683 | 4.2% | 3.9% | ollama: 3 |
| vendor-fix | 5511 | 963 | 8.4% | 8.5% | ollama: 14 |
| category | 20533 | 2975 | 30.4% | 27.3% | ollama: 50 |
| date | 4823 | 2049 | 8.9% | 17.1% | ollama: 5 |
| note | 15185 | 2768 | 23.2% | 25.6% | ollama: 50 |

Most request time: **category** (27.3%). Most tokens: **category** (30.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7426
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/column-locks-v3.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `a0837c4fb13f`, stock `13571dac3037`.
