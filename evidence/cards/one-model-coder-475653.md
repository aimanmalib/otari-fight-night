# Fight card: Otari Fight Night

**one-model-coder** beat the stock team by **+52.2 points**: net repair 85.2% vs 33.0% on 50 rows (56 messy, 88 problems), preset `medium`. Generated 2026-11-25T22:49:12+00:00.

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
| Team file | `teams/stock.yml` | `teams/one-model-coder.yml` |
| Models | `qwen2.5:3b` | `qwen2.5-coder:1.5b` |
| Net repair | 33.0% | **85.2%** (+52.2) |
| Problems fixed | 37 / 88 | 75 / 88 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 76.4% | 94.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 18 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 31 | 94 |
| Request seconds (including failures) | 70.8 | 100.3 |
| Requests | 12 | 146 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 17.1 | 86.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 70.6%, vendor 18.2%, amount 60.0%, category 38.5%, note 25.0%

Repair rate per column, yours: date 100.0%, vendor 95.5%, amount 93.3%, category 76.9%, note 37.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 146 |
| Errors | 0 | 0 |
| Prompt tokens | 17460 | 65421 |
| Completion tokens | 6355 | 11746 |
| Avg gateway latency (ms) | 5864 | 649 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5-coder:1.5b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5-coder:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5-coder:1.5b | 3 | 55 | 7.1 | 0 | 0 |
| sweep-again | qwen2.5-coder:1.5b | 4 | 50 | 6.6 | 1 | 0 |
| amount | qwen2.5-coder:1.5b | 10 | 50 | 9.8 | 0 | 0 |
| vendor-keep | qwen2.5-coder:1.5b | 2 | 29 | 5.4 | 0 | 0 |
| vendor-fix | qwen2.5-coder:1.5b | 21 | 21 | 11.5 | 0 | 0 |
| category | qwen2.5-coder:1.5b | 50 | 50 | 29.3 | 0 | 0 |
| date | qwen2.5-coder:1.5b | 5 | 50 | 17.2 | 0 | 0 |
| note | qwen2.5-coder:1.5b | 50 | 50 | 13.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 52 | 0.3% | 0.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3776 | 901 | 6.1% | 7.1% | ollama: 3 |
| sweep-again | 3689 | 812 | 5.8% | 6.5% | ollama: 4 |
| amount | 6991 | 1148 | 10.5% | 9.8% | ollama: 10 |
| vendor-keep | 1986 | 714 | 3.5% | 5.3% | ollama: 2 |
| vendor-fix | 8269 | 1334 | 12.4% | 11.5% | ollama: 21 |
| category | 20532 | 3463 | 31.1% | 29.2% | ollama: 50 |
| date | 4818 | 2367 | 9.3% | 17.1% | ollama: 5 |
| note | 15184 | 955 | 20.9% | 12.9% | ollama: 50 |

Most request time: **category** (29.2%). Most tokens: **category** (31.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5-coder:1.5b` d7372fd82851
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-coder.yml SEED=475653 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2cb23bf6c944`. Team file sha256 `94760f7d0dc4`, stock `13571dac3037`.
