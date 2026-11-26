# Fight card: Otari Fight Night

**rulebook** beat the stock team by **+3.3 points**: net repair 54.4% vs 51.1% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T00:36:36+00:00.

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
| Net repair | 51.1% | **54.4%** (+3.3) |
| Problems fixed | 53 / 90 | 68 / 90 |
| Clean cells broken | 7 | 19 |
| Cells exactly right (reference) | 82.4% | 83.9% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 1 |
| Rows a model lost or garbled (kept as-is) | 17 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 39 | 41 |
| Request seconds (including failures) | 79.8 | 75.2 |
| Requests | 13 | 19 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 26.5 | 28.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 73.9%, vendor 16.7%, amount 88.9%, category 47.8%, note 75.0%

Repair rate per column, yours: date 87.0%, vendor 61.1%, amount 100.0%, category 56.5%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 19 |
| Errors | 0 | 0 |
| Prompt tokens | 19007 | 21726 |
| Completion tokens | 7003 | 6634 |
| Avg gateway latency (ms) | 6103 | 3921 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| clean | qwen2.5:3b | 13 | 64 | 40.7 | 7 | 0 |
| check | qwen2.5:3b | 6 | 52 | 34.4 | 1 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| clean | 13198 | 3631 | 59.3% | 54.2% | ollama: 13 |
| check | 8528 | 3003 | 40.7% | 45.8% | ollama: 6 |

Most request time: **clean** (54.2%). Most tokens: **clean** (59.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 3540
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/rulebook.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `9c749c558a82`, stock `13571dac3037`.
