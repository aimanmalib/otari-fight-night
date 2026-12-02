# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+38.5 points**: net repair 97.8% vs 59.3% on 50 rows (61 messy, 91 problems), preset `medium`. Generated 2026-12-02T11:47:05+00:00.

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
| Net repair | 59.3% | **97.8%** (+38.5) |
| Problems fixed | 57 / 91 | 89 / 91 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 85.2% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 16 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 56 | 91 |
| Request seconds (including failures) | 76.0 | 174.2 |
| Requests | 13 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 30.7 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 90.5%, vendor 25.0%, amount 100.0%, category 50.0%, note 33.3%

Repair rate per column, yours: date 95.2%, vendor 100.0%, amount 94.7%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 18695 | 107016 |
| Completion tokens | 6758 | 14695 |
| Avg gateway latency (ms) | 5812 | 610 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 2.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 6.8 | 2 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.6 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 31 | 31 | 17.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 19 | 19 | 16.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 37.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 32.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 363 | 226 | 0.5% | 1.5% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4401 | 848 | 4.3% | 3.9% | ollama: 4 |
| sweep-again | 4206 | 775 | 4.1% | 3.7% | ollama: 5 |
| amount | 23516 | 1634 | 20.7% | 10.1% | ollama: 50 |
| vendor-keep | 6991 | 1915 | 7.3% | 9.7% | ollama: 31 |
| vendor-fix | 7487 | 1306 | 7.2% | 9.2% | ollama: 19 |
| category | 20516 | 2958 | 19.3% | 21.4% | ollama: 50 |
| date | 24357 | 2478 | 22.0% | 21.8% | ollama: 50 |
| note | 15179 | 2555 | 14.6% | 18.7% | ollama: 50 |

Most request time: **date** (21.8%). Most tokens: **date** (22.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=248155 PRESET=medium ROWS=50 make fight`. Messy file sha256 `8f13dd744296`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
