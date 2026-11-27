# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+62.5 points**: net repair 95.5% vs 33.0% on 50 rows (56 messy, 88 problems), preset `medium`. Generated 2026-11-27T07:36:23+00:00.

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
| Team file | `teams/stock.yml` | `teams/column-locks-v3.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 33.0% | **95.5%** (+62.5) |
| Problems fixed | 37 / 88 | 84 / 88 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 76.4% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 17 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 94 |
| Request seconds (including failures) | 113.6 | 246.2 |
| Requests | 12 | 148 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 17.1 | 32.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 76.5%, vendor 13.6%, amount 46.7%, category 46.2%, note 25.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 93.3%, category 100.0%, note 62.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 148 |
| Errors | 0 | 0 |
| Prompt tokens | 17465 | 66262 |
| Completion tokens | 6684 | 12698 |
| Avg gateway latency (ms) | 9343 | 1567 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 11.8 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 11.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 17.5 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 29 | 7.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 21 | 21 | 29.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 65.2 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 36.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 66.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.3% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4179 | 818 | 6.3% | 4.8% | ollama: 4 |
| sweep-again | 4141 | 760 | 6.2% | 4.6% | ollama: 5 |
| amount | 6991 | 1058 | 10.2% | 7.1% | ollama: 10 |
| vendor-keep | 1986 | 569 | 3.2% | 3.1% | ollama: 2 |
| vendor-fix | 8269 | 1450 | 12.3% | 11.9% | ollama: 21 |
| category | 20530 | 2955 | 29.7% | 26.5% | ollama: 50 |
| date | 4812 | 2047 | 8.7% | 14.6% | ollama: 5 |
| note | 15178 | 3003 | 23.0% | 27.0% | ollama: 50 |

Most request time: **note** (27.0%). Most tokens: **category** (29.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7426
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/column-locks-v3.yml SEED=475653 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2cb23bf6c944`. Team file sha256 `a0837c4fb13f`, stock `13571dac3037`.
