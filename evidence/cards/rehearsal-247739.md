# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+52.9 points**: net repair 97.8% vs 44.9% on 50 rows (61 messy, 89 problems), preset `medium`. Generated 2026-12-02T12:10:02+00:00.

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
| Net repair | 44.9% | **97.8%** (+52.9) |
| Problems fixed | 47 / 89 | 87 / 89 |
| Clean cells broken | 7 | 0 |
| Cells exactly right (reference) | 80.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 53 | 88 |
| Request seconds (including failures) | 90.9 | 170.2 |
| Requests | 13 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 23.3 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.3%, vendor 27.3%, amount 78.6%, category 25.0%, note 70.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 80.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 18777 | 107233 |
| Completion tokens | 7833 | 14369 |
| Avg gateway latency (ms) | 6949 | 605 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 2.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 6.3 | 5 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.5 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 30 | 30 | 15.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 20 | 20 | 16.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.6 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 357 | 221 | 0.5% | 1.6% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4420 | 758 | 4.3% | 3.7% | ollama: 4 |
| sweep-again | 4153 | 760 | 4.0% | 3.8% | ollama: 5 |
| amount | 23521 | 1508 | 20.6% | 10.1% | ollama: 50 |
| vendor-keep | 6790 | 1734 | 7.0% | 9.2% | ollama: 30 |
| vendor-fix | 7869 | 1379 | 7.6% | 9.9% | ollama: 20 |
| category | 20544 | 2917 | 19.3% | 22.1% | ollama: 50 |
| date | 24377 | 2475 | 22.1% | 19.7% | ollama: 50 |
| note | 15202 | 2617 | 14.7% | 19.8% | ollama: 50 |

Most request time: **category** (22.1%). Most tokens: **date** (22.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=247739 PRESET=medium ROWS=50 make fight`. Messy file sha256 `04883068f623`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
