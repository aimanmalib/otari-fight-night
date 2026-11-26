# Fight card: Otari Fight Night

**rulebook** beat the stock team by **+14.2 points**: net repair 69.6% vs 55.4% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-26T00:39:07+00:00.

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
| Team file | `teams/stock.yml` | `teams/rulebook.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 55.4% | **69.6%** (+14.2) |
| Problems fixed | 54 / 92 | 68 / 92 |
| Clean cells broken | 3 | 4 |
| Cells exactly right (reference) | 83.6% | 88.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 15 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 49 |
| Request seconds (including failures) | 72.1 | 76.8 |
| Requests | 12 | 17 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 28.7 | 36.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 79.2%, vendor 33.3%, amount 83.3%, category 41.4%, note 50.0%

Repair rate per column, yours: date 83.3%, vendor 40.0%, amount 100.0%, category 75.9%, note 33.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 17 |
| Errors | 0 | 0 |
| Prompt tokens | 17433 | 19561 |
| Completion tokens | 6354 | 6836 |
| Avg gateway latency (ms) | 5974 | 4483 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| clean | qwen2.5:3b | 12 | 56 | 43.6 | 4 | 0 |
| check | qwen2.5:3b | 5 | 50 | 33.2 | 1 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| clean | 12071 | 3905 | 60.5% | 56.8% | ollama: 12 |
| check | 7490 | 2931 | 39.5% | 43.2% | ollama: 5 |

Most request time: **clean** (56.8%). Most tokens: **clean** (60.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 3540
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/rulebook.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `9c749c558a82`, stock `13571dac3037`.
