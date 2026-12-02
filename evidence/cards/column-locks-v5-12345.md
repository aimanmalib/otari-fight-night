# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+80.2 points**: net repair 100.0% vs 19.8% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T09:23:13+00:00.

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
| Net repair | 19.8% | **100.0%** (+80.2) |
| Problems fixed | 42 / 81 | 81 / 81 |
| Clean cells broken | 26 | 0 |
| Cells exactly right (reference) | 75.5% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 93 |
| Request seconds (including failures) | 75.2 | 171.0 |
| Requests | 12 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 10.3 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 60.0%, vendor 23.5%, amount 92.3%, category 46.4%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 17568 | 104358 |
| Completion tokens | 6544 | 14675 |
| Avg gateway latency (ms) | 6222 | 613 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 7.2 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.2 | 2 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 34 | 34 | 19.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 411 | 0.8% | 2.8% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3968 | 833 | 4.0% | 4.2% | ollama: 4 |
| sweep-again | 3886 | 730 | 3.9% | 3.6% | ollama: 5 |
| amount | 23501 | 1511 | 21.0% | 10.0% | ollama: 50 |
| vendor-keep | 7661 | 2206 | 8.3% | 11.5% | ollama: 34 |
| vendor-fix | 6312 | 1101 | 6.2% | 8.0% | ollama: 16 |
| category | 20515 | 2862 | 19.6% | 21.5% | ollama: 50 |
| date | 22809 | 2471 | 21.2% | 19.0% | ollama: 50 |
| note | 15176 | 2550 | 14.9% | 19.4% | ollama: 50 |

Most request time: **category** (21.5%). Most tokens: **date** (21.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
