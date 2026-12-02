# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+25.5 points**: net repair 97.2% vs 71.7% on 50 rows (57 messy, 106 problems), preset `medium`. Generated 2026-12-02T16:02:03+00:00.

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
| Net repair | 71.7% | **97.2%** (+25.5) |
| Problems fixed | 78 / 106 | 103 / 106 |
| Clean cells broken | 2 | 0 |
| Cells exactly right (reference) | 86.0% | 98.8% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 39 | 94 |
| Request seconds (including failures) | 78.1 | 167.8 |
| Requests | 12 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 37.2 | 33.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 92.9%, vendor 57.1%, amount 88.9%, category 66.7%, note 44.4%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 17558 | 106856 |
| Completion tokens | 6622 | 13785 |
| Avg gateway latency (ms) | 6471 | 607 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.8 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.6 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 30 | 30 | 14.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 20 | 20 | 17.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.2 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.2% | 0.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4231 | 818 | 4.2% | 4.1% | ollama: 4 |
| sweep-again | 4144 | 760 | 4.1% | 3.9% | ollama: 5 |
| amount | 23514 | 1517 | 20.7% | 10.1% | ollama: 50 |
| vendor-keep | 6798 | 1353 | 6.8% | 8.8% | ollama: 30 |
| vendor-fix | 7879 | 1387 | 7.7% | 10.4% | ollama: 20 |
| category | 20561 | 2741 | 19.3% | 21.6% | ollama: 50 |
| date | 24359 | 2465 | 22.2% | 20.0% | ollama: 50 |
| note | 15194 | 2706 | 14.8% | 20.7% | ollama: 50 |

Most request time: **category** (21.6%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=4419 PRESET=medium ROWS=50 make fight`. Messy file sha256 `316267b611aa`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
