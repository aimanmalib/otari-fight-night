# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+36.6 points**: net repair 98.0% vs 61.4% on 50 rows (64 messy, 101 problems), preset `medium`. Generated 2026-12-02T17:07:47+00:00.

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
| Net repair | 61.4% | **98.0%** (+36.6) |
| Problems fixed | 64 / 101 | 99 / 101 |
| Clean cells broken | 2 | 0 |
| Cells exactly right (reference) | 84.4% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 11 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 90 |
| Request seconds (including failures) | 80.6 | 160.9 |
| Requests | 14 | 263 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 31.8 | 33.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 18.8%, amount 95.2%, category 57.1%, note 41.7%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 263 |
| Errors | 0 | 0 |
| Prompt tokens | 20052 | 106847 |
| Completion tokens | 7111 | 14020 |
| Avg gateway latency (ms) | 5724 | 577 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 1.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 61 | 7.4 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 36 | 36 | 17.5 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 34.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 31.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 540 | 124 | 0.5% | 1.0% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4797 | 910 | 4.7% | 4.6% | ollama: 5 |
| sweep-again | 4166 | 760 | 4.1% | 3.9% | ollama: 5 |
| amount | 23533 | 1601 | 20.8% | 10.7% | ollama: 50 |
| vendor-keep | 8135 | 1928 | 8.3% | 10.9% | ollama: 36 |
| vendor-fix | 5537 | 983 | 5.4% | 7.4% | ollama: 14 |
| category | 20557 | 2762 | 19.3% | 21.5% | ollama: 50 |
| date | 24384 | 2486 | 22.2% | 20.2% | ollama: 50 |
| note | 15198 | 2466 | 14.6% | 19.8% | ollama: 50 |

Most request time: **category** (21.5%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=995201 PRESET=medium ROWS=50 make fight`. Messy file sha256 `59d80856c326`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
