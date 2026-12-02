# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+49.0 points**: net repair 99.0% vs 50.0% on 50 rows (61 messy, 98 problems), preset `medium`. Generated 2026-12-02T14:42:37+00:00.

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
| Net repair | 50.0% | **99.0%** (+49.0) |
| Problems fixed | 50 / 98 | 97 / 98 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 79.2% | 99.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 17 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 32 | 90 |
| Request seconds (including failures) | 87.1 | 171.3 |
| Requests | 13 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 25.9 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 80.6%, vendor 16.7%, amount 64.7%, category 38.1%, note 27.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 90.9%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 18951 | 106230 |
| Completion tokens | 7685 | 14408 |
| Avg gateway latency (ms) | 6663 | 616 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 3.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 6.8 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 35 | 35 | 17.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.5 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 34.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 363 | 236 | 0.5% | 1.8% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4390 | 833 | 4.3% | 4.0% | ollama: 4 |
| sweep-again | 4130 | 760 | 4.1% | 3.7% | ollama: 5 |
| amount | 23499 | 1467 | 20.7% | 9.8% | ollama: 50 |
| vendor-keep | 7906 | 1854 | 8.1% | 10.1% | ollama: 35 |
| vendor-fix | 5893 | 970 | 5.7% | 7.2% | ollama: 15 |
| category | 20514 | 2917 | 19.4% | 21.9% | ollama: 50 |
| date | 24346 | 2457 | 22.2% | 19.8% | ollama: 50 |
| note | 15189 | 2914 | 15.0% | 21.7% | ollama: 50 |

Most request time: **category** (21.9%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=705397 PRESET=medium ROWS=50 make fight`. Messy file sha256 `e0992137f408`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
