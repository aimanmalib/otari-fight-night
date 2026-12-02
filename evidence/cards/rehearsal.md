# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+40.9 points**: net repair 96.6% vs 55.7% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-12-02T09:36:44+00:00.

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
| Net repair | 55.7% | **96.6%** (+40.9) |
| Problems fixed | 58 / 88 | 85 / 88 |
| Clean cells broken | 9 | 0 |
| Cells exactly right (reference) | 84.7% | 97.6% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 28 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 51 | 68 |
| Request seconds (including failures) | 81.0 | 176.5 |
| Requests | 13 | 268 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.9 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.0%, vendor 39.1%, amount 100.0%, category 59.1%, note 0.0%

Repair rate per column, yours: date 95.0%, vendor 95.7%, amount 94.7%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 268 |
| Errors | 0 | 0 |
| Prompt tokens | 18911 | 107312 |
| Completion tokens | 7107 | 14776 |
| Avg gateway latency (ms) | 6186 | 619 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 6.9 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 5.4 | 17 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 5.4 | 11 | 0 |
| amount | qwen2.5:1.5b | 51 | 51 | 17.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 33 | 33 | 16.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 18 | 18 | 15.2 | 0 | 0 |
| category | qwen2.5:3b | 51 | 51 | 38.3 | 0 | 0 |
| date | qwen2.5:3b | 51 | 51 | 33.2 | 0 | 0 |
| note | qwen2.5:3b | 51 | 51 | 38.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 717 | 609 | 1.1% | 3.9% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4260 | 623 | 4.0% | 3.1% | ollama: 4 |
| sweep-again | 3996 | 610 | 3.8% | 3.0% | ollama: 5 |
| amount | 24024 | 1555 | 21.0% | 9.8% | ollama: 51 |
| vendor-keep | 7461 | 1749 | 7.5% | 9.2% | ollama: 33 |
| vendor-fix | 7107 | 1245 | 6.8% | 8.6% | ollama: 18 |
| category | 20949 | 3019 | 19.6% | 21.7% | ollama: 51 |
| date | 23292 | 2509 | 21.1% | 18.8% | ollama: 51 |
| note | 15506 | 2857 | 15.0% | 21.8% | ollama: 51 |

Most request time: **note** (21.8%). Most tokens: **date** (21.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=919241 PRESET=medium ROWS=50 make fight`. Messy file sha256 `628e34261cbb`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
