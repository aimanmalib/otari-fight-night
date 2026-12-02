# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+46.0 points**: net repair 94.6% vs 48.6% on 50 rows (59 messy, 74 problems), preset `medium`. Generated 2026-12-02T04:32:17+00:00.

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
| Net repair | 48.6% | **94.6%** (+46.0) |
| Problems fixed | 50 / 74 | 71 / 74 |
| Clean cells broken | 14 | 1 |
| Cells exactly right (reference) | 85.4% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 7 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 59 | 93 |
| Request seconds (including failures) | 86.6 | 144.0 |
| Requests | 12 | 183 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 25.2 | 32.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 100.0%, vendor 33.3%, amount 94.4%, category 26.7%, note 40.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 70.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 183 |
| Errors | 0 | 0 |
| Prompt tokens | 17449 | 80075 |
| Completion tokens | 7631 | 12235 |
| Avg gateway latency (ms) | 7177 | 750 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 3.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.6 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.0 | 1 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 42 | 6.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 8 | 8 | 8.0 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.9 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 539 | 264 | 0.9% | 2.4% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4038 | 833 | 5.3% | 4.6% | ollama: 4 |
| sweep-again | 3893 | 745 | 5.0% | 4.1% | ollama: 5 |
| amount | 6987 | 1066 | 8.7% | 6.3% | ollama: 10 |
| vendor-keep | 2880 | 803 | 4.0% | 4.2% | ollama: 3 |
| vendor-fix | 3165 | 565 | 4.0% | 5.5% | ollama: 8 |
| category | 20534 | 2922 | 25.4% | 26.3% | ollama: 50 |
| date | 22833 | 2471 | 27.4% | 22.8% | ollama: 50 |
| note | 15206 | 2566 | 19.3% | 23.7% | ollama: 50 |

Most request time: **category** (26.3%). Most tokens: **date** (27.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=244962 PRESET=medium ROWS=50 make fight`. Messy file sha256 `aaa37a0ade53`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
