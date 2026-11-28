# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+36.2 points**: net repair 94.0% vs 57.8% on 50 rows (56 messy, 83 problems), preset `medium`. Generated 2026-11-28T13:35:59+00:00.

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
| Net repair | 57.8% | **94.0%** (+36.2) |
| Problems fixed | 53 / 83 | 78 / 83 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 86.0% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 22 | 6 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 92 |
| Request seconds (including failures) | 75.4 | 134.4 |
| Requests | 12 | 140 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.9 | 32.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 69.6%, vendor 30.8%, amount 93.3%, category 63.0%, note 40.0%

Repair rate per column, yours: date 87.0%, vendor 100.0%, amount 93.3%, category 100.0%, note 80.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 140 |
| Errors | 0 | 0 |
| Prompt tokens | 17403 | 62828 |
| Completion tokens | 6597 | 11958 |
| Avg gateway latency (ms) | 6248 | 922 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.1 | 3 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 38 | 5.4 | 3 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 9.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.8 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 37.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3945 | 758 | 6.3% | 4.6% | ollama: 4 |
| sweep-again | 3872 | 760 | 6.2% | 4.7% | ollama: 5 |
| amount | 6967 | 1052 | 10.7% | 6.5% | ollama: 10 |
| vendor-keep | 2656 | 678 | 4.5% | 4.0% | ollama: 3 |
| vendor-fix | 4730 | 782 | 7.4% | 7.3% | ollama: 12 |
| category | 20520 | 2889 | 31.3% | 27.4% | ollama: 50 |
| date | 4791 | 2035 | 9.1% | 17.3% | ollama: 5 |
| note | 15171 | 2966 | 24.3% | 28.0% | ollama: 50 |

Most request time: **note** (28.0%). Most tokens: **category** (31.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=988644 PRESET=medium ROWS=50 make fight`. Messy file sha256 `cdd3d7b51786`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
