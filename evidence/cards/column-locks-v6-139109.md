# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+41.0 points**: net repair 98.7% vs 57.7% on 50 rows (64 messy, 78 problems), preset `medium`. Generated 2026-12-02T11:34:35+00:00.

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
| Net repair | 57.7% | **98.7%** (+41.0) |
| Problems fixed | 53 / 78 | 77 / 78 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 86.8% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 21 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 87 |
| Request seconds (including failures) | 82.9 | 167.7 |
| Requests | 14 | 263 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.9 | 33.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 84.2%, vendor 53.8%, amount 100.0%, category 43.5%, note 62.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 263 |
| Errors | 0 | 0 |
| Prompt tokens | 19978 | 105790 |
| Completion tokens | 7303 | 14422 |
| Avg gateway latency (ms) | 5886 | 596 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 61 | 7.1 | 5 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 15.4 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 41 | 41 | 23.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 9 | 9 | 7.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 401 | 0.8% | 2.7% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4763 | 835 | 4.7% | 4.2% | ollama: 5 |
| sweep-again | 4177 | 775 | 4.1% | 3.8% | ollama: 5 |
| amount | 23486 | 1339 | 20.7% | 9.2% | ollama: 50 |
| vendor-keep | 9234 | 2559 | 9.8% | 13.9% | ollama: 41 |
| vendor-fix | 3546 | 625 | 3.5% | 4.6% | ollama: 9 |
| category | 20511 | 2842 | 19.4% | 21.8% | ollama: 50 |
| date | 24356 | 2469 | 22.3% | 19.7% | ollama: 50 |
| note | 15187 | 2577 | 14.8% | 19.9% | ollama: 50 |

Most request time: **category** (21.8%). Most tokens: **date** (22.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=139109 PRESET=medium ROWS=50 make fight`. Messy file sha256 `ab5d088ec9fc`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
