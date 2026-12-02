# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+35.2 points**: net repair 98.1% vs 62.9% on 50 rows (64 messy, 105 problems), preset `medium`. Generated 2026-12-02T16:51:03+00:00.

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
| Net repair | 62.9% | **98.1%** (+35.2) |
| Problems fixed | 71 / 105 | 103 / 105 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 84.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 89 |
| Request seconds (including failures) | 82.5 | 179.1 |
| Requests | 14 | 263 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.6 | 33.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 5.9%, amount 90.9%, category 69.6%, note 54.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 81.8%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 263 |
| Errors | 0 | 0 |
| Prompt tokens | 20088 | 107039 |
| Completion tokens | 7291 | 15051 |
| Avg gateway latency (ms) | 5854 | 632 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 7.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 61 | 7.5 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.5 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 33 | 33 | 18.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 14.0 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.9 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 35.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 37.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 526 | 693 | 1.0% | 4.2% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4753 | 910 | 4.6% | 4.2% | ollama: 5 |
| sweep-again | 4123 | 760 | 4.0% | 3.5% | ollama: 5 |
| amount | 23492 | 1435 | 20.4% | 9.2% | ollama: 50 |
| vendor-keep | 7446 | 1881 | 7.6% | 10.3% | ollama: 33 |
| vendor-fix | 6681 | 1107 | 6.4% | 7.8% | ollama: 17 |
| category | 20507 | 2870 | 19.1% | 20.0% | ollama: 50 |
| date | 24333 | 2455 | 21.9% | 19.6% | ollama: 50 |
| note | 15178 | 2940 | 14.8% | 21.1% | ollama: 50 |

Most request time: **note** (21.1%). Most tokens: **date** (21.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=20261128 PRESET=medium ROWS=50 make fight`. Messy file sha256 `ae51e58eaaf6`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
