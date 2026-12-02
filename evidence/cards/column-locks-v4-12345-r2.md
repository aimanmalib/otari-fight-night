# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+79.0 points**: net repair 100.0% vs 21.0% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T04:40:26+00:00.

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
| Net repair | 21.0% | **100.0%** (+79.0) |
| Problems fixed | 43 / 81 | 81 / 81 |
| Clean cells broken | 26 | 0 |
| Cells exactly right (reference) | 75.8% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 90 |
| Request seconds (including failures) | 72.7 | 143.0 |
| Requests | 12 | 191 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 10.9 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 29.4%, amount 84.6%, category 46.4%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 191 |
| Errors | 0 | 0 |
| Prompt tokens | 17570 | 82599 |
| Completion tokens | 6548 | 12590 |
| Avg gateway latency (ms) | 6022 | 712 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.3 | 5 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.5 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 34 | 5.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.6 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 32.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 401 | 1.0% | 3.1% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3968 | 833 | 5.0% | 4.4% | ollama: 4 |
| sweep-again | 3886 | 685 | 4.8% | 3.7% | ollama: 5 |
| amount | 6981 | 1057 | 8.4% | 5.9% | ollama: 10 |
| vendor-keep | 2422 | 718 | 3.3% | 3.7% | ollama: 3 |
| vendor-fix | 6312 | 1101 | 7.8% | 9.3% | ollama: 16 |
| category | 20515 | 2820 | 24.5% | 24.9% | ollama: 50 |
| date | 22809 | 2477 | 26.6% | 22.4% | ollama: 50 |
| note | 15176 | 2498 | 18.6% | 22.6% | ollama: 50 |

Most request time: **category** (24.9%). Most tokens: **date** (26.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
