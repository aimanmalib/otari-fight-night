# Fight card: Otari Fight Night

**no-vote-fallback** beat the stock team by **+29.3 points**: net repair 90.2% vs 60.9% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-28T13:24:57+00:00.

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
| Team file | `teams/stock.yml` | `teams/no-vote-fallback.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 60.9% | **90.2%** (+29.3) |
| Problems fixed | 60 / 92 | 89 / 92 |
| Clean cells broken | 4 | 6 |
| Cells exactly right (reference) | 85.6% | 96.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 44 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 51 |
| Request seconds (including failures) | 83.0 | 156.2 |
| Requests | 12 | 153 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 31.6 | 30.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.7%, vendor 33.3%, amount 94.4%, category 48.3%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 94.4%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 153 |
| Errors | 0 | 0 |
| Prompt tokens | 17383 | 69966 |
| Completion tokens | 7233 | 13186 |
| Avg gateway latency (ms) | 6869 | 975 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| amount | qwen2.5:1.5b | 11 | 55 | 9.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 39 | 7.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 14.2 | 0 | 0 |
| repeats-groceries | qwen2.5:3b | 1 | 8 | 1.4 | 3 | 0 |
| repeats-dining | qwen2.5:3b | 1 | 9 | 1.5 | 4 | 0 |
| repeats-transport | qwen2.5:3b | 1 | 3 | 0.2 | 3 | 0 |
| repeats-utilities | qwen2.5:3b | 1 | 5 | 0.9 | 1 | 0 |
| repeats-rent | qwen2.5:3b | 1 | 3 | 1.6 | 0 | 0 |
| repeats-entertainment | qwen2.5:3b | 1 | 11 | 1.0 | 7 | 0 |
| repeats-health | qwen2.5:3b | 1 | 6 | 0.6 | 3 | 0 |
| repeats-office | qwen2.5:3b | 1 | 10 | 1.3 | 4 | 0 |
| repeats-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| again-groceries | qwen2.5:3b | 1 | 8 | 1.2 | 4 | 0 |
| again-dining | qwen2.5:3b | 1 | 9 | 1.4 | 4 | 0 |
| again-transport | qwen2.5:3b | 1 | 3 | 0.4 | 2 | 0 |
| again-utilities | qwen2.5:3b | 1 | 5 | 0.9 | 1 | 0 |
| again-rent | qwen2.5:3b | 1 | 1 | 0.3 | 1 | 0 |
| again-entertainment | qwen2.5:3b | 1 | 9 | 1.6 | 1 | 0 |
| again-health | qwen2.5:3b | 1 | 5 | 0.7 | 2 | 0 |
| again-office | qwen2.5:3b | 1 | 9 | 1.2 | 3 | 0 |
| again-other | qwen2.5:3b | 1 | 1 | 0.2 | 1 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.8 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 24.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 46.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 43 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| amount | 7830 | 1066 | 10.7% | 6.0% | ollama: 11 |
| vendor-keep | 2743 | 967 | 4.5% | 4.7% | ollama: 3 |
| vendor-fix | 6490 | 1132 | 9.2% | 9.1% | ollama: 16 |
| repeats-groceries | 707 | 108 | 1.0% | 0.9% | ollama: 1 |
| repeats-dining | 775 | 108 | 1.1% | 0.9% | ollama: 1 |
| repeats-transport | 429 | 2 | 0.5% | 0.2% | ollama: 1 |
| repeats-utilities | 540 | 67 | 0.7% | 0.6% | ollama: 1 |
| repeats-rent | 434 | 130 | 0.7% | 1.0% | ollama: 1 |
| repeats-entertainment | 879 | 67 | 1.1% | 0.7% | ollama: 1 |
| repeats-health | 601 | 35 | 0.8% | 0.4% | ollama: 1 |
| repeats-office | 815 | 99 | 1.1% | 0.9% | ollama: 1 |
| repeats-other | 0 | 0 | 0.0% | 0.0% | n/a |
| again-groceries | 707 | 87 | 1.0% | 0.7% | ollama: 1 |
| again-dining | 775 | 108 | 1.1% | 0.9% | ollama: 1 |
| again-transport | 429 | 19 | 0.5% | 0.2% | ollama: 1 |
| again-utilities | 540 | 67 | 0.7% | 0.6% | ollama: 1 |
| again-rent | 316 | 2 | 0.4% | 0.2% | ollama: 1 |
| again-entertainment | 767 | 131 | 1.1% | 1.0% | ollama: 1 |
| again-health | 543 | 51 | 0.7% | 0.4% | ollama: 1 |
| again-office | 760 | 99 | 1.0% | 0.8% | ollama: 1 |
| again-other | 315 | 2 | 0.4% | 0.1% | ollama: 1 |
| category | 21077 | 2956 | 28.9% | 24.2% | ollama: 50 |
| date | 4872 | 2097 | 8.4% | 15.4% | ollama: 5 |
| note | 16450 | 3743 | 24.3% | 29.8% | ollama: 50 |

Most request time: **note** (29.8%). Most tokens: **category** (28.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7407
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/no-vote-fallback.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `e48657cb2e50`, stock `13571dac3037`.
