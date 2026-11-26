# Fight card: Otari Fight Night

**ablate-no-category** beat the stock team by **+16.1 points**: net repair 70.1% vs 54.0% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T02:00:48+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-category.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 54.0% | **70.1%** (+16.1) |
| Problems fixed | 63 / 87 | 62 / 87 |
| Clean cells broken | 16 | 1 |
| Cells exactly right (reference) | 84.6% | 89.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 18 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 76 |
| Request seconds (including failures) | 75.2 | 98.8 |
| Requests | 13 | 93 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.0 | 24.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 21.4%, amount 100.0%, category 63.6%, note 87.5%

Repair rate per column, yours: date 95.8%, vendor 92.9%, amount 100.0%, category 0.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 93 |
| Errors | 0 | 0 |
| Prompt tokens | 19028 | 43591 |
| Completion tokens | 6632 | 9267 |
| Avg gateway latency (ms) | 5754 | 1027 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.4 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.1 | 13 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 52 | 5.6 | 4 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.7 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 6.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 9.8 | 1 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 389 | 1.8% | 4.5% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 683 | 9.4% | 5.2% | ollama: 4 |
| sweep-again | 4018 | 715 | 9.0% | 5.7% | ollama: 5 |
| amount | 6996 | 1053 | 15.2% | 8.8% | ollama: 10 |
| vendor-keep | 2604 | 807 | 6.5% | 6.1% | ollama: 3 |
| vendor-fix | 5126 | 784 | 11.2% | 9.9% | ollama: 13 |
| date | 4823 | 2034 | 13.0% | 23.7% | ollama: 5 |
| note | 15204 | 2802 | 34.1% | 36.1% | ollama: 50 |

Most request time: **note** (36.1%). Most tokens: **note** (34.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 5944
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-category.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `87ee1bf65e47`, stock `13571dac3037`.
