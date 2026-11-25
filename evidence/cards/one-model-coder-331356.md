# Fight card: Otari Fight Night

**one-model-coder** beat the stock team by **+25.0 points**: net repair 90.0% vs 65.0% on 50 rows (58 messy, 100 problems), preset `medium`. Generated 2026-11-25T22:37:47+00:00.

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
| Net repair | 65.0% | **90.0%** (+25.0) |
| Problems fixed | 70 / 100 | 91 / 100 |
| Clean cells broken | 5 | 1 |
| Cells exactly right (reference) | 84.8% | 96.0% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 72 | 91 |
| Request seconds (including failures) | 75.9 | 97.5 |
| Requests | 12 | 142 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 33.7 | 90.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.3%, vendor 23.8%, amount 90.0%, category 77.8%, note 55.6%

Repair rate per column, yours: date 100.0%, vendor 85.7%, amount 95.0%, category 85.2%, note 88.9%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 142 |
| Errors | 0 | 0 |
| Prompt tokens | 17359 | 64308 |
| Completion tokens | 6784 | 11438 |
| Avg gateway latency (ms) | 6292 | 649 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5-coder:1.5b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5-coder:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5-coder:1.5b | 3 | 57 | 6.6 | 3 | 0 |
| sweep-again | qwen2.5-coder:1.5b | 4 | 50 | 6.6 | 0 | 0 |
| amount | qwen2.5-coder:1.5b | 10 | 50 | 9.6 | 0 | 0 |
| vendor-keep | qwen2.5-coder:1.5b | 2 | 33 | 5.6 | 0 | 0 |
| vendor-fix | qwen2.5-coder:1.5b | 17 | 17 | 9.3 | 0 | 0 |
| category | qwen2.5-coder:1.5b | 50 | 50 | 28.7 | 0 | 0 |
| date | qwen2.5-coder:1.5b | 5 | 50 | 17.2 | 0 | 0 |
| note | qwen2.5-coder:1.5b | 50 | 50 | 13.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 52 | 0.3% | 0.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3907 | 837 | 6.3% | 6.8% | ollama: 3 |
| sweep-again | 3703 | 828 | 6.0% | 6.8% | ollama: 4 |
| amount | 7005 | 1145 | 10.8% | 9.8% | ollama: 10 |
| vendor-keep | 2213 | 741 | 3.9% | 5.7% | ollama: 2 |
| vendor-fix | 6706 | 1096 | 10.3% | 9.6% | ollama: 17 |
| category | 20546 | 3368 | 31.6% | 29.5% | ollama: 50 |
| date | 4837 | 2357 | 9.5% | 17.6% | ollama: 5 |
| note | 15215 | 1014 | 21.4% | 13.7% | ollama: 50 |

Most request time: **category** (29.5%). Most tokens: **category** (31.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5-coder:1.5b` d7372fd82851
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-coder.yml SEED=331356 PRESET=medium ROWS=50 make fight`. Messy file sha256 `96736067e223`. Team file sha256 `94760f7d0dc4`, stock `13571dac3037`.
