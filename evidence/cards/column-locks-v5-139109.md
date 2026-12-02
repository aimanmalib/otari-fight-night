# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+34.7 points**: net repair 96.2% vs 61.5% on 50 rows (64 messy, 78 problems), preset `medium`. Generated 2026-12-02T11:11:49+00:00.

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
| Net repair | 61.5% | **96.2%** (+34.7) |
| Problems fixed | 53 / 78 | 75 / 78 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 88.0% | 95.6% |
| Duplicates kept | 0 | 2 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 19 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 47 | 78 |
| Request seconds (including failures) | 83.1 | 185.4 |
| Requests | 13 | 273 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 31.9 | 32.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 84.2%, vendor 46.2%, amount 86.7%, category 52.2%, note 75.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 62.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 273 |
| Errors | 0 | 0 |
| Prompt tokens | 19008 | 107803 |
| Completion tokens | 7183 | 15145 |
| Avg gateway latency (ms) | 6347 | 627 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 61 | 7.3 | 11 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 53 | 5.7 | 8 | 0 |
| amount | qwen2.5:1.5b | 52 | 52 | 17.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 42 | 42 | 24.1 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 10 | 10 | 8.8 | 0 | 0 |
| category | qwen2.5:3b | 52 | 52 | 41.8 | 0 | 0 |
| date | qwen2.5:3b | 52 | 52 | 37.1 | 0 | 0 |
| note | qwen2.5:3b | 52 | 52 | 38.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 401 | 0.8% | 2.6% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4518 | 870 | 4.4% | 4.0% | ollama: 5 |
| sweep-again | 4047 | 685 | 3.8% | 3.1% | ollama: 5 |
| amount | 24433 | 1503 | 21.1% | 9.3% | ollama: 52 |
| vendor-keep | 9462 | 2633 | 9.8% | 13.0% | ollama: 42 |
| vendor-fix | 3944 | 700 | 3.8% | 4.7% | ollama: 10 |
| category | 21340 | 2988 | 19.8% | 22.5% | ollama: 52 |
| date | 23727 | 2563 | 21.4% | 20.0% | ollama: 52 |
| note | 15802 | 2802 | 15.1% | 20.7% | ollama: 52 |

Most request time: **category** (22.5%). Most tokens: **date** (21.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=139109 PRESET=medium ROWS=50 make fight`. Messy file sha256 `ab5d088ec9fc`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
