# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+47.3 points**: net repair 90.5% vs 43.2% on 50 rows (59 messy, 74 problems), preset `medium`. Generated 2026-12-02T04:11:45+00:00.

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
| Net repair | 43.2% | **90.5%** (+47.3) |
| Problems fixed | 45 / 74 | 68 / 74 |
| Clean cells broken | 13 | 1 |
| Cells exactly right (reference) | 83.8% | 97.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 49 | 92 |
| Request seconds (including failures) | 77.3 | 135.6 |
| Requests | 12 | 138 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 22.4 | 31.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 95.5%, vendor 33.3%, amount 77.8%, category 13.3%, note 50.0%

Repair rate per column, yours: date 86.4%, vendor 100.0%, amount 100.0%, category 100.0%, note 70.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 138 |
| Errors | 0 | 0 |
| Prompt tokens | 17540 | 62076 |
| Completion tokens | 6543 | 11781 |
| Avg gateway latency (ms) | 6402 | 948 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 3.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 7.1 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.1 | 2 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 42 | 7.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 8 | 8 | 7.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.3 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 24.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 539 | 264 | 1.1% | 2.8% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4038 | 833 | 6.6% | 5.3% | ollama: 4 |
| sweep-again | 3893 | 730 | 6.3% | 4.5% | ollama: 5 |
| amount | 6987 | 1066 | 10.9% | 6.8% | ollama: 10 |
| vendor-keep | 2880 | 881 | 5.1% | 5.2% | ollama: 3 |
| vendor-fix | 3165 | 565 | 5.1% | 5.2% | ollama: 8 |
| category | 20534 | 2877 | 31.7% | 27.5% | ollama: 50 |
| date | 4834 | 2042 | 9.3% | 17.9% | ollama: 5 |
| note | 15206 | 2523 | 24.0% | 24.8% | ollama: 50 |

Most request time: **category** (27.5%). Most tokens: **category** (31.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=244962 PRESET=medium ROWS=50 make fight`. Messy file sha256 `aaa37a0ade53`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
