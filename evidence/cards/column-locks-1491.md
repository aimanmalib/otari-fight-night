# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+24.7 points**: net repair 81.7% vs 57.0% on 50 rows (71 messy, 93 problems), preset `medium`. Generated 2026-11-25T19:26:13+00:00.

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
| Net repair | 57.0% | **81.7%** (+24.7) |
| Problems fixed | 54 / 93 | 80 / 93 |
| Clean cells broken | 1 | 4 |
| Cells exactly right (reference) | 84.0% | 93.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 35 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 36 | 81 |
| Request seconds (including failures) | 87.9 | 87.7 |
| Requests | 15 | 36 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.5 | 28.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.2%, vendor 25.0%, amount 81.0%, category 41.2%, note 25.0%

Repair rate per column, yours: date 92.6%, vendor 80.0%, amount 90.5%, category 88.2%, note 62.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 15 | 36 |
| Errors | 0 | 0 |
| Prompt tokens | 21713 | 31789 |
| Completion tokens | 7790 | 9011 |
| Avg gateway latency (ms) | 5828 | 2400 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 4.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 69 | 7.4 | 3 | 0 |
| sweep-again | qwen2.5:1.5b | 4 | 50 | 6.0 | 0 | 0 |
| amount | qwen2.5:1.5b | 3 | 50 | 7.4 | 4 | 0 |
| vendor | qwen2.5:1.5b | 5 | 50 | 7.3 | 1 | 0 |
| category | qwen2.5:3b | 10 | 50 | 26.0 | 0 | 0 |
| date | qwen2.5:3b | 3 | 50 | 23.0 | 0 | 0 |
| note | qwen2.5:1.5b | 5 | 50 | 6.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 348 | 358 | 1.7% | 4.5% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4755 | 923 | 13.9% | 8.5% | ollama: 4 |
| sweep-again | 3675 | 758 | 10.9% | 6.8% | ollama: 4 |
| amount | 4086 | 962 | 12.4% | 8.4% | ollama: 3 |
| vendor | 4518 | 899 | 13.3% | 8.3% | ollama: 5 |
| category | 6353 | 2257 | 21.1% | 29.7% | ollama: 10 |
| date | 3996 | 2035 | 14.8% | 26.2% | ollama: 3 |
| note | 4058 | 819 | 12.0% | 7.6% | ollama: 5 |

Most request time: **category** (29.7%). Most tokens: **category** (21.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6658
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=1491 PRESET=medium ROWS=50 make fight`. Messy file sha256 `9a22475cb158`. Team file sha256 `aea5f3c254cc`, stock `13571dac3037`.
