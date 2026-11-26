# Fight card: Otari Fight Night

**ablate-no-sweep-again** beat the stock team by **+52.3 points**: net repair 95.6% vs 43.3% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T01:21:48+00:00.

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
| Net repair | 43.3% | **95.6%** (+52.3) |
| Problems fixed | 56 / 90 | 88 / 90 |
| Clean cells broken | 17 | 2 |
| Cells exactly right (reference) | 80.0% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 35 |
| Request seconds (including failures) | 78.8 | 132.0 |
| Requests | 13 | 140 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 22.4 | 32.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.3%, vendor 27.8%, amount 88.9%, category 43.5%, note 87.5%

Repair rate per column, yours: date 95.7%, vendor 100.0%, amount 94.4%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 140 |
| Errors | 0 | 0 |
| Prompt tokens | 18970 | 60605 |
| Completion tokens | 6991 | 11532 |
| Avg gateway latency (ms) | 6027 | 901 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.8 | 7 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.3 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 177 | 1.2% | 1.8% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 773 | 7.0% | 4.4% | ollama: 4 |
| amount | 6996 | 1057 | 11.2% | 6.6% | ollama: 10 |
| vendor-keep | 2563 | 695 | 4.5% | 4.0% | ollama: 3 |
| vendor-fix | 5511 | 963 | 9.0% | 9.0% | ollama: 14 |
| category | 20533 | 2939 | 32.5% | 28.2% | ollama: 50 |
| date | 4823 | 2090 | 9.6% | 17.8% | ollama: 5 |
| note | 15185 | 2838 | 25.0% | 28.2% | ollama: 50 |

Most request time: **category** (28.2%). Most tokens: **category** (32.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-sweep-again.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `dc5db51a8a43`, stock `13571dac3037`.
