# Fight card: Otari Fight Night

**ablate-no-amount** beat the stock team by **+19.6 points**: net repair 75.9% vs 56.3% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T01:28:41+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-amount.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 56.3% | **75.9%** (+19.6) |
| Problems fixed | 63 / 87 | 66 / 87 |
| Clean cells broken | 14 | 0 |
| Cells exactly right (reference) | 85.4% | 91.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 13 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 79 |
| Request seconds (including failures) | 75.9 | 128.2 |
| Requests | 13 | 133 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.2 | 26.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 63.6%, note 75.0%

Repair rate per column, yours: date 95.8%, vendor 100.0%, amount 0.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 133 |
| Errors | 0 | 0 |
| Prompt tokens | 19026 | 57075 |
| Completion tokens | 6655 | 11257 |
| Avg gateway latency (ms) | 5756 | 928 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.7 | 9 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 5.6 | 4 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 5.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 10.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.0 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 379 | 1.4% | 3.4% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4276 | 759 | 7.4% | 4.4% | ollama: 4 |
| sweep-again | 3960 | 700 | 6.8% | 4.3% | ollama: 5 |
| vendor-keep | 2614 | 732 | 4.9% | 4.4% | ollama: 3 |
| vendor-fix | 5128 | 853 | 8.8% | 8.2% | ollama: 13 |
| category | 20534 | 2915 | 34.3% | 28.9% | ollama: 50 |
| date | 4819 | 2034 | 10.0% | 18.1% | ollama: 5 |
| note | 15200 | 2885 | 26.5% | 28.3% | ollama: 50 |

Most request time: **category** (28.9%). Most tokens: **category** (34.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6136
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-amount.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `9f4a4ee9d33b`, stock `13571dac3037`.
