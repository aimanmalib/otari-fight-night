# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+31.7 points**: net repair 94.1% vs 62.4% on 50 rows (57 messy, 85 problems), preset `medium`. Generated 2026-12-02T04:04:02+00:00.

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
| Net repair | 62.4% | **94.1%** (+31.7) |
| Problems fixed | 55 / 85 | 80 / 85 |
| Clean cells broken | 2 | 0 |
| Cells exactly right (reference) | 87.2% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 15 | 11 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 83 |
| Request seconds (including failures) | 75.2 | 136.5 |
| Requests | 12 | 140 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.3 | 32.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 68.0%, vendor 42.9%, amount 89.5%, category 45.5%, note 100.0%

Repair rate per column, yours: date 88.0%, vendor 85.7%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 140 |
| Errors | 0 | 0 |
| Prompt tokens | 17560 | 62946 |
| Completion tokens | 6617 | 11899 |
| Avg gateway latency (ms) | 6231 | 922 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.6 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.1 | 11 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.1 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 38 | 6.1 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 12 | 12 | 10.4 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.7% | 2.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4033 | 833 | 6.5% | 4.9% | ollama: 4 |
| sweep-again | 3887 | 595 | 6.0% | 3.7% | ollama: 5 |
| amount | 6982 | 1057 | 10.7% | 6.7% | ollama: 10 |
| vendor-keep | 2653 | 778 | 4.6% | 4.4% | ollama: 3 |
| vendor-fix | 4727 | 833 | 7.4% | 7.6% | ollama: 12 |
| category | 20518 | 2886 | 31.3% | 28.3% | ollama: 50 |
| date | 4801 | 2042 | 9.1% | 17.2% | ollama: 5 |
| note | 15173 | 2555 | 23.7% | 24.6% | ollama: 50 |

Most request time: **category** (28.3%). Most tokens: **category** (31.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=261301 PRESET=medium ROWS=50 make fight`. Messy file sha256 `b4c3273d0f20`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
