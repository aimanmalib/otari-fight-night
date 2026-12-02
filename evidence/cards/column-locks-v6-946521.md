# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+34.0 points**: net repair 98.0% vs 64.0% on 50 rows (60 messy, 100 problems), preset `medium`. Generated 2026-12-02T11:38:43+00:00.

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
| Net repair | 64.0% | **98.0%** (+34.0) |
| Problems fixed | 67 / 100 | 98 / 100 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 85.6% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 28 | 91 |
| Request seconds (including failures) | 75.4 | 170.5 |
| Requests | 12 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 33.2 | 33.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 90.5%, vendor 40.0%, amount 100.0%, category 51.9%, note 60.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 86.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 17703 | 106841 |
| Completion tokens | 6640 | 14132 |
| Avg gateway latency (ms) | 6244 | 600 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 1.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 58 | 6.7 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.2 | 1 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 18.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 32 | 32 | 15.8 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 18 | 18 | 15.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.9 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 358 | 91 | 0.4% | 0.7% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4357 | 833 | 4.3% | 3.9% | ollama: 4 |
| sweep-again | 4154 | 745 | 4.0% | 3.7% | ollama: 5 |
| amount | 23523 | 1477 | 20.7% | 11.1% | ollama: 50 |
| vendor-keep | 7233 | 1709 | 7.4% | 9.3% | ollama: 32 |
| vendor-fix | 7088 | 1244 | 6.9% | 9.0% | ollama: 18 |
| category | 20541 | 2911 | 19.4% | 22.8% | ollama: 50 |
| date | 24380 | 2473 | 22.2% | 19.6% | ollama: 50 |
| note | 15207 | 2649 | 14.8% | 19.9% | ollama: 50 |

Most request time: **category** (22.8%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=946521 PRESET=medium ROWS=50 make fight`. Messy file sha256 `451fe786467e`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
