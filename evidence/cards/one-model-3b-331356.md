# Fight card: Otari Fight Night

**one-model-3b** beat the stock team by **+29.0 points**: net repair 94.0% vs 65.0% on 50 rows (58 messy, 100 problems), preset `medium`. Generated 2026-11-25T22:34:48+00:00.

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
| Team file | `teams/stock.yml` | `teams/one-model-3b.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 65.0% | **94.0%** (+29.0) |
| Problems fixed | 69 / 100 | 95 / 100 |
| Clean cells broken | 4 | 1 |
| Cells exactly right (reference) | 84.8% | 97.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 9 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 72 | 78 |
| Request seconds (including failures) | 76.2 | 191.9 |
| Requests | 12 | 139 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 33.7 | 48.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.3%, vendor 28.6%, amount 90.0%, category 74.1%, note 44.4%

Repair rate per column, yours: date 95.7%, vendor 81.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 139 |
| Errors | 0 | 0 |
| Prompt tokens | 17354 | 62666 |
| Completion tokens | 6779 | 16062 |
| Avg gateway latency (ms) | 6315 | 1342 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:3b | 3 | 57 | 27.2 | 8 | 0 |
| sweep-again | qwen2.5:3b | 4 | 51 | 34.8 | 1 | 0 |
| amount | qwen2.5:3b | 5 | 50 | 13.3 | 0 | 0 |
| vendor-keep | qwen2.5:3b | 4 | 33 | 8.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 14.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.3% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3907 | 2418 | 8.0% | 14.2% | ollama: 3 |
| sweep-again | 3763 | 3139 | 8.8% | 18.1% | ollama: 4 |
| amount | 4942 | 1096 | 7.7% | 6.9% | ollama: 5 |
| vendor-keep | 2561 | 645 | 4.1% | 4.1% | ollama: 4 |
| vendor-fix | 6704 | 1185 | 10.0% | 7.6% | ollama: 17 |
| category | 20553 | 2882 | 29.8% | 19.1% | ollama: 50 |
| date | 4843 | 2041 | 8.7% | 12.0% | ollama: 5 |
| note | 15217 | 2618 | 22.7% | 17.6% | ollama: 50 |

Most request time: **category** (19.1%). Most tokens: **category** (29.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-3b.yml SEED=331356 PRESET=medium ROWS=50 make fight`. Messy file sha256 `96736067e223`. Team file sha256 `8ea1d0d65db6`, stock `13571dac3037`.
