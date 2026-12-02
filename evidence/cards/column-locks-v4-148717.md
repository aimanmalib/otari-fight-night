# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+42.1 points**: net repair 96.8% vs 54.7% on 50 rows (63 messy, 95 problems), preset `medium`. Generated 2026-12-02T04:16:22+00:00.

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
| Net repair | 54.7% | **96.8%** (+42.1) |
| Problems fixed | 63 / 95 | 92 / 95 |
| Clean cells broken | 11 | 0 |
| Cells exactly right (reference) | 83.5% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 23 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 59 | 70 |
| Request seconds (including failures) | 83.2 | 148.8 |
| Requests | 13 | 190 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.3 | 33.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 81.8%, vendor 13.3%, amount 96.0%, category 56.0%, note 62.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 92.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 190 |
| Errors | 0 | 0 |
| Prompt tokens | 18806 | 82665 |
| Completion tokens | 7169 | 12583 |
| Avg gateway latency (ms) | 6360 | 746 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 5.9 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 6.1 | 11 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 5.1 | 12 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 35 | 5.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 524 | 396 | 1.0% | 4.0% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 713 | 5.2% | 4.1% | ollama: 4 |
| sweep-again | 3971 | 595 | 4.8% | 3.4% | ollama: 5 |
| amount | 7005 | 1053 | 8.5% | 6.1% | ollama: 10 |
| vendor-keep | 2487 | 761 | 3.4% | 3.8% | ollama: 3 |
| vendor-fix | 5917 | 1025 | 7.3% | 8.6% | ollama: 15 |
| category | 20518 | 2951 | 24.6% | 25.1% | ollama: 50 |
| date | 22801 | 2463 | 26.5% | 21.8% | ollama: 50 |
| note | 15170 | 2626 | 18.7% | 23.1% | ollama: 50 |

Most request time: **category** (25.1%). Most tokens: **date** (26.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=148717 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2493f6d092b5`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
