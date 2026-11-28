# Fight card: Otari Fight Night

**no-vote-fallback** beat the stock team by **+33.4 points**: net repair 92.0% vs 58.6% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-28T13:16:35+00:00.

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
| Net repair | 58.6% | **92.0%** (+33.4) |
| Problems fixed | 64 / 87 | 85 / 87 |
| Clean cells broken | 13 | 5 |
| Cells exactly right (reference) | 86.2% | 97.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 49 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 49 | 42 |
| Request seconds (including failures) | 75.5 | 166.2 |
| Requests | 13 | 157 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 30.4 | 31.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 68.2%, note 75.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 94.7%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 157 |
| Errors | 0 | 0 |
| Prompt tokens | 19022 | 71991 |
| Completion tokens | 6712 | 13382 |
| Avg gateway latency (ms) | 5771 | 968 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| amount | qwen2.5:1.5b | 12 | 60 | 9.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 42 | 7.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 18 | 18 | 14.9 | 0 | 0 |
| repeats-groceries | qwen2.5:3b | 1 | 12 | 1.6 | 3 | 0 |
| repeats-dining | qwen2.5:3b | 1 | 14 | 1.3 | 6 | 0 |
| repeats-transport | qwen2.5:3b | 1 | 7 | 0.8 | 3 | 0 |
| repeats-utilities | qwen2.5:3b | 1 | 4 | 0.5 | 2 | 0 |
| repeats-rent | qwen2.5:3b | 1 | 4 | 0.8 | 1 | 0 |
| repeats-entertainment | qwen2.5:3b | 1 | 7 | 0.8 | 2 | 0 |
| repeats-health | qwen2.5:3b | 1 | 8 | 1.0 | 4 | 0 |
| repeats-office | qwen2.5:3b | 1 | 3 | 0.2 | 3 | 0 |
| repeats-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| again-groceries | qwen2.5:3b | 1 | 10 | 0.9 | 6 | 0 |
| again-dining | qwen2.5:3b | 1 | 11 | 1.3 | 5 | 0 |
| again-transport | qwen2.5:3b | 1 | 6 | 0.7 | 3 | 0 |
| again-utilities | qwen2.5:3b | 1 | 4 | 0.5 | 2 | 0 |
| again-rent | qwen2.5:3b | 1 | 4 | 0.5 | 2 | 0 |
| again-entertainment | qwen2.5:3b | 1 | 5 | 0.9 | 1 | 0 |
| again-health | qwen2.5:3b | 1 | 7 | 1.1 | 3 | 0 |
| again-office | qwen2.5:3b | 1 | 3 | 0.2 | 3 | 0 |
| again-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 46.1 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 47.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 409 | 1.1% | 2.8% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| amount | 8536 | 1057 | 11.2% | 5.6% | ollama: 12 |
| vendor-keep | 2926 | 963 | 4.6% | 4.4% | ollama: 3 |
| vendor-fix | 7297 | 1224 | 10.0% | 9.0% | ollama: 18 |
| repeats-groceries | 931 | 115 | 1.2% | 0.9% | ollama: 1 |
| repeats-dining | 1062 | 83 | 1.3% | 0.8% | ollama: 1 |
| repeats-transport | 651 | 51 | 0.8% | 0.5% | ollama: 1 |
| repeats-utilities | 477 | 35 | 0.6% | 0.3% | ollama: 1 |
| repeats-rent | 500 | 51 | 0.6% | 0.5% | ollama: 1 |
| repeats-entertainment | 650 | 51 | 0.8% | 0.5% | ollama: 1 |
| repeats-health | 706 | 66 | 0.9% | 0.6% | ollama: 1 |
| repeats-office | 423 | 2 | 0.5% | 0.1% | ollama: 1 |
| repeats-other | 0 | 0 | 0.0% | 0.0% | n/a |
| again-groceries | 815 | 67 | 1.0% | 0.5% | ollama: 1 |
| again-dining | 891 | 99 | 1.2% | 0.8% | ollama: 1 |
| again-transport | 597 | 51 | 0.8% | 0.4% | ollama: 1 |
| again-utilities | 477 | 35 | 0.6% | 0.3% | ollama: 1 |
| again-rent | 500 | 35 | 0.6% | 0.3% | ollama: 1 |
| again-entertainment | 539 | 67 | 0.7% | 0.5% | ollama: 1 |
| again-health | 649 | 87 | 0.9% | 0.7% | ollama: 1 |
| again-office | 423 | 2 | 0.5% | 0.1% | ollama: 1 |
| again-other | 0 | 0 | 0.0% | 0.0% | n/a |
| category | 21076 | 3049 | 28.3% | 27.8% | ollama: 50 |
| date | 4871 | 2034 | 8.1% | 13.9% | ollama: 5 |
| note | 16450 | 3749 | 23.7% | 28.6% | ollama: 50 |

Most request time: **note** (28.6%). Most tokens: **category** (28.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7407
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/no-vote-fallback.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `e48657cb2e50`, stock `13571dac3037`.
