# Fight card: Otari Fight Night

**no-vote-fallback** beat the stock team by **+52.2 points**: net repair 93.3% vs 41.1% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-28T13:20:55+00:00.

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
| Net repair | 41.1% | **93.3%** (+52.2) |
| Problems fixed | 52 / 90 | 86 / 90 |
| Clean cells broken | 15 | 2 |
| Cells exactly right (reference) | 79.2% | 97.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 19 | 55 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 39 | 36 |
| Request seconds (including failures) | 85.7 | 171.7 |
| Requests | 13 | 159 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 21.3 | 32.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 73.9%, vendor 16.7%, amount 88.9%, category 43.5%, note 75.0%

Repair rate per column, yours: date 95.7%, vendor 100.0%, amount 88.9%, category 95.7%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 159 |
| Errors | 0 | 0 |
| Prompt tokens | 19011 | 72596 |
| Completion tokens | 7457 | 13171 |
| Avg gateway latency (ms) | 6547 | 965 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| amount | qwen2.5:1.5b | 12 | 60 | 10.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 41 | 7.1 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 19 | 19 | 16.7 | 0 | 0 |
| repeats-groceries | qwen2.5:3b | 1 | 9 | 0.8 | 6 | 0 |
| repeats-dining | qwen2.5:3b | 1 | 7 | 0.8 | 5 | 0 |
| repeats-transport | qwen2.5:3b | 1 | 8 | 0.8 | 5 | 0 |
| repeats-utilities | qwen2.5:3b | 1 | 7 | 1.0 | 3 | 0 |
| repeats-rent | qwen2.5:3b | 1 | 3 | 0.2 | 3 | 0 |
| repeats-entertainment | qwen2.5:3b | 1 | 8 | 1.5 | 4 | 0 |
| repeats-health | qwen2.5:3b | 1 | 12 | 1.9 | 2 | 0 |
| repeats-office | qwen2.5:3b | 1 | 6 | 1.1 | 0 | 0 |
| repeats-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| again-groceries | qwen2.5:3b | 1 | 8 | 0.9 | 5 | 0 |
| again-dining | qwen2.5:3b | 1 | 6 | 0.8 | 3 | 0 |
| again-transport | qwen2.5:3b | 1 | 7 | 1.3 | 1 | 0 |
| again-utilities | qwen2.5:3b | 1 | 6 | 0.7 | 3 | 0 |
| again-rent | qwen2.5:3b | 1 | 3 | 0.2 | 3 | 0 |
| again-entertainment | qwen2.5:3b | 1 | 7 | 0.9 | 3 | 0 |
| again-health | qwen2.5:3b | 1 | 8 | 0.7 | 6 | 0 |
| again-office | qwen2.5:3b | 1 | 5 | 0.7 | 2 | 0 |
| again-other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 39.4 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 32.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 48.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 177 | 1.0% | 1.5% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| amount | 8531 | 1051 | 11.2% | 6.0% | ollama: 12 |
| vendor-keep | 2881 | 878 | 4.4% | 4.1% | ollama: 3 |
| vendor-fix | 7686 | 1305 | 10.5% | 9.7% | ollama: 19 |
| repeats-groceries | 769 | 45 | 0.9% | 0.5% | ollama: 1 |
| repeats-dining | 662 | 45 | 0.8% | 0.4% | ollama: 1 |
| repeats-transport | 702 | 45 | 0.9% | 0.5% | ollama: 1 |
| repeats-utilities | 651 | 51 | 0.8% | 0.6% | ollama: 1 |
| repeats-rent | 433 | 2 | 0.5% | 0.1% | ollama: 1 |
| repeats-entertainment | 710 | 51 | 0.9% | 0.9% | ollama: 1 |
| repeats-health | 943 | 147 | 1.3% | 1.1% | ollama: 1 |
| repeats-office | 595 | 83 | 0.8% | 0.7% | ollama: 1 |
| repeats-other | 0 | 0 | 0.0% | 0.0% | n/a |
| again-groceries | 711 | 66 | 0.9% | 0.5% | ollama: 1 |
| again-dining | 602 | 51 | 0.8% | 0.5% | ollama: 1 |
| again-transport | 644 | 99 | 0.9% | 0.7% | ollama: 1 |
| again-utilities | 596 | 51 | 0.8% | 0.4% | ollama: 1 |
| again-rent | 433 | 2 | 0.5% | 0.1% | ollama: 1 |
| again-entertainment | 652 | 67 | 0.8% | 0.5% | ollama: 1 |
| again-health | 716 | 45 | 0.9% | 0.4% | ollama: 1 |
| again-office | 538 | 51 | 0.7% | 0.4% | ollama: 1 |
| again-other | 0 | 0 | 0.0% | 0.0% | n/a |
| category | 21074 | 3000 | 28.1% | 22.9% | ollama: 50 |
| date | 4882 | 2090 | 8.1% | 18.9% | ollama: 5 |
| note | 16463 | 3769 | 23.6% | 28.4% | ollama: 50 |

Most request time: **note** (28.4%). Most tokens: **category** (28.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7407
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/no-vote-fallback.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `e48657cb2e50`, stock `13571dac3037`.
