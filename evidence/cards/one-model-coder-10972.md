# Fight card: Otari Fight Night

**one-model-coder** beat the stock team by **+29.4 points**: net repair 85.9% vs 56.5% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-25T22:26:38+00:00.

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
| Net repair | 56.5% | **85.9%** (+29.4) |
| Problems fixed | 56 / 92 | 81 / 92 |
| Clean cells broken | 4 | 2 |
| Cells exactly right (reference) | 84.0% | 94.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 90 |
| Request seconds (including failures) | 73.7 | 102.1 |
| Requests | 12 | 140 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 29.3 | 86.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 33.3%, amount 88.9%, category 41.4%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 93.3%, amount 100.0%, category 79.3%, note 33.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 140 |
| Errors | 0 | 0 |
| Prompt tokens | 17437 | 63288 |
| Completion tokens | 6585 | 11566 |
| Avg gateway latency (ms) | 6102 | 665 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5-coder:1.5b | 1 | 1 | 0.4 | 0 | 0 |
| junk-again | qwen2.5-coder:1.5b | 1 | 1 | 0.4 | 0 | 0 |
| sweep | qwen2.5-coder:1.5b | 3 | 55 | 7.0 | 0 | 0 |
| sweep-again | qwen2.5-coder:1.5b | 4 | 50 | 8.0 | 0 | 0 |
| amount | qwen2.5-coder:1.5b | 10 | 50 | 9.7 | 0 | 0 |
| vendor-keep | qwen2.5-coder:1.5b | 2 | 36 | 6.1 | 0 | 0 |
| vendor-fix | qwen2.5-coder:1.5b | 14 | 14 | 9.6 | 0 | 0 |
| category | qwen2.5-coder:1.5b | 50 | 50 | 28.9 | 0 | 0 |
| date | qwen2.5-coder:1.5b | 5 | 50 | 17.1 | 0 | 0 |
| note | qwen2.5-coder:1.5b | 50 | 50 | 15.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 38 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 172 | 47 | 0.3% | 0.4% | ollama: 1 |
| sweep | 3787 | 885 | 6.2% | 6.8% | ollama: 3 |
| sweep-again | 3704 | 1042 | 6.3% | 7.8% | ollama: 4 |
| amount | 7006 | 1143 | 10.9% | 9.5% | ollama: 10 |
| vendor-keep | 2374 | 807 | 4.2% | 6.0% | ollama: 2 |
| vendor-fix | 5523 | 884 | 8.6% | 9.4% | ollama: 14 |
| category | 20530 | 3388 | 32.0% | 28.3% | ollama: 50 |
| date | 4824 | 2360 | 9.6% | 16.8% | ollama: 5 |
| note | 15196 | 972 | 21.6% | 14.7% | ollama: 50 |

Most request time: **category** (28.3%). Most tokens: **category** (32.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5-coder:1.5b` d7372fd82851
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-coder.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `94760f7d0dc4`, stock `13571dac3037`.
