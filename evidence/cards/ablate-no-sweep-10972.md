# Fight card: Otari Fight Night

**ablate-no-sweep** beat the stock team by **+36.9 points**: net repair 97.8% vs 60.9% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-26T01:14:34+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-sweep.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 60.9% | **97.8%** (+36.9) |
| Problems fixed | 60 / 92 | 90 / 92 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 85.6% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 29 | 45 |
| Request seconds (including failures) | 72.3 | 132.5 |
| Requests | 12 | 138 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 31.6 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 46.7%, amount 100.0%, category 41.4%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 138 |
| Errors | 0 | 0 |
| Prompt tokens | 17466 | 59981 |
| Completion tokens | 6430 | 11821 |
| Avg gateway latency (ms) | 5986 | 926 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 55 | 6.6 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.8 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.7% | 2.6% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep-again | 4201 | 835 | 7.0% | 5.0% | ollama: 5 |
| amount | 7006 | 1053 | 11.2% | 6.7% | ollama: 10 |
| vendor-keep | 2543 | 789 | 4.6% | 4.4% | ollama: 3 |
| vendor-fix | 5523 | 930 | 9.0% | 8.7% | ollama: 14 |
| category | 20528 | 2974 | 32.7% | 28.0% | ollama: 50 |
| date | 4818 | 2081 | 9.6% | 17.7% | ollama: 5 |
| note | 15190 | 2839 | 25.1% | 27.0% | ollama: 50 |

Most request time: **category** (28.0%). Most tokens: **category** (32.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-sweep.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `7998e91d0f0f`, stock `13571dac3037`.
