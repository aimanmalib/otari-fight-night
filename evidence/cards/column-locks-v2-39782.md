# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+44.3 points**: net repair 98.7% vs 54.4% on 50 rows (57 messy, 79 problems), preset `medium`. Generated 2026-11-28T13:39:34+00:00.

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
| Net repair | 54.4% | **98.7%** (+44.3) |
| Problems fixed | 48 / 79 | 78 / 79 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 85.6% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 4 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 39 | 90 |
| Request seconds (including failures) | 75.6 | 136.6 |
| Requests | 12 | 140 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.2 | 33.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 100.0%, vendor 35.7%, amount 78.9%, category 39.1%, note 0.0%

Repair rate per column, yours: date 100.0%, vendor 92.9%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 140 |
| Errors | 0 | 0 |
| Prompt tokens | 17485 | 63033 |
| Completion tokens | 6624 | 12112 |
| Avg gateway latency (ms) | 6261 | 931 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.3 | 3 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.1 | 1 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 38 | 5.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.8 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 38.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 182 | 43 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4040 | 788 | 6.4% | 4.6% | ollama: 4 |
| sweep-again | 3900 | 745 | 6.2% | 4.5% | ollama: 5 |
| amount | 6994 | 1065 | 10.7% | 6.6% | ollama: 10 |
| vendor-keep | 2660 | 722 | 4.5% | 4.1% | ollama: 3 |
| vendor-fix | 4726 | 801 | 7.4% | 7.8% | ollama: 12 |
| category | 20527 | 2868 | 31.1% | 26.9% | ollama: 50 |
| date | 4823 | 2056 | 9.2% | 17.2% | ollama: 5 |
| note | 15181 | 3024 | 24.2% | 27.8% | ollama: 50 |

Most request time: **note** (27.8%). Most tokens: **category** (31.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=39782 PRESET=medium ROWS=50 make fight`. Messy file sha256 `b521c21b1163`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
