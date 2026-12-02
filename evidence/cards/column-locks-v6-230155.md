# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+44.5 points**: net repair 96.7% vs 52.2% on 50 rows (65 messy, 90 problems), preset `medium`. Generated 2026-12-02T17:03:42+00:00.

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
| Net repair | 52.2% | **96.7%** (+44.5) |
| Problems fixed | 51 / 90 | 87 / 90 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 82.8% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 90 |
| Request seconds (including failures) | 85.9 | 167.4 |
| Requests | 13 | 264 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.0 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.7%, vendor 10.5%, amount 94.4%, category 27.3%, note 57.1%

Repair rate per column, yours: date 100.0%, vendor 94.7%, amount 100.0%, category 95.5%, note 85.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 264 |
| Errors | 0 | 0 |
| Prompt tokens | 18918 | 106939 |
| Completion tokens | 7624 | 14248 |
| Avg gateway latency (ms) | 6571 | 599 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 5 | 5 | 5.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 7.0 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 34 | 34 | 16.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.2 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 888 | 492 | 1.1% | 3.4% | ollama: 5 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4449 | 863 | 4.4% | 4.2% | ollama: 4 |
| sweep-again | 4123 | 760 | 4.0% | 3.7% | ollama: 5 |
| amount | 23493 | 1402 | 20.5% | 9.6% | ollama: 50 |
| vendor-keep | 7663 | 1719 | 7.7% | 9.7% | ollama: 34 |
| vendor-fix | 6288 | 1093 | 6.1% | 8.0% | ollama: 16 |
| category | 20503 | 2732 | 19.2% | 21.0% | ollama: 50 |
| date | 24350 | 2468 | 22.1% | 19.5% | ollama: 50 |
| note | 15182 | 2719 | 14.8% | 20.9% | ollama: 50 |

Most request time: **category** (21.0%). Most tokens: **date** (22.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=230155 PRESET=medium ROWS=50 make fight`. Messy file sha256 `a3a5f3fd24e8`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
