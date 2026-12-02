# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+55.2 points**: net repair 97.9% vs 42.7% on 50 rows (60 messy, 96 problems), preset `medium`. Generated 2026-12-02T11:20:17+00:00.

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
| Net repair | 42.7% | **97.9%** (+55.2) |
| Problems fixed | 62 / 96 | 95 / 96 |
| Clean cells broken | 21 | 1 |
| Cells exactly right (reference) | 78.8% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 52 | 90 |
| Request seconds (including failures) | 76.8 | 182.3 |
| Requests | 12 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 22.1 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 90.5%, vendor 29.2%, amount 100.0%, category 33.3%, note 88.9%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 88.9%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 17666 | 104804 |
| Completion tokens | 6778 | 15834 |
| Avg gateway latency (ms) | 6358 | 654 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.9 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 18.1 | 3 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 32 | 32 | 15.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 18 | 18 | 15.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.7 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 536 | 416 | 0.8% | 2.6% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4084 | 863 | 4.1% | 3.8% | ollama: 4 |
| sweep-again | 3893 | 2319 | 5.1% | 10.0% | ollama: 5 |
| amount | 23506 | 1501 | 20.7% | 9.3% | ollama: 50 |
| vendor-keep | 7211 | 1486 | 7.2% | 8.4% | ollama: 32 |
| vendor-fix | 7086 | 1209 | 6.9% | 8.3% | ollama: 18 |
| category | 20511 | 2942 | 19.4% | 20.7% | ollama: 50 |
| date | 22804 | 2481 | 21.0% | 18.3% | ollama: 50 |
| note | 15173 | 2617 | 14.7% | 18.7% | ollama: 50 |

Most request time: **category** (20.7%). Most tokens: **date** (21.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=530926 PRESET=medium ROWS=50 make fight`. Messy file sha256 `9ce747574cf4`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
