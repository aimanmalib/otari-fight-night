# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+46.0 points**: net repair 92.0% vs 46.0% on 50 rows (61 messy, 87 problems), preset `medium`. Generated 2026-11-28T13:28:46+00:00.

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
| Net repair | 46.0% | **92.0%** (+46.0) |
| Problems fixed | 46 / 87 | 80 / 87 |
| Clean cells broken | 6 | 0 |
| Cells exactly right (reference) | 81.6% | 97.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 4 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 88 |
| Request seconds (including failures) | 82.5 | 143.7 |
| Requests | 13 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 23.8 | 31.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 75.0%, vendor 35.0%, amount 94.1%, category 29.2%, note 40.0%

Repair rate per column, yours: date 75.0%, vendor 100.0%, amount 94.1%, category 100.0%, note 80.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 18844 | 64974 |
| Completion tokens | 7129 | 12322 |
| Avg gateway latency (ms) | 6232 | 929 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 8.0 | 2 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 2 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 33 | 5.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 16.0 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.8 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 43 | 0.3% | 0.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4278 | 878 | 6.7% | 5.6% | ollama: 4 |
| sweep-again | 3907 | 730 | 6.0% | 4.4% | ollama: 5 |
| amount | 7003 | 1054 | 10.4% | 6.4% | ollama: 10 |
| vendor-keep | 2388 | 726 | 4.0% | 4.0% | ollama: 3 |
| vendor-fix | 6689 | 1163 | 10.2% | 11.1% | ollama: 17 |
| category | 20527 | 2932 | 30.3% | 27.0% | ollama: 50 |
| date | 4821 | 2049 | 8.9% | 16.4% | ollama: 5 |
| note | 15189 | 2747 | 23.2% | 24.7% | ollama: 50 |

Most request time: **category** (27.0%). Most tokens: **category** (30.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=588998 PRESET=medium ROWS=50 make fight`. Messy file sha256 `d545a6db7209`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
