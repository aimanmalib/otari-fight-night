# Fight card: Otari Fight Night

**one-model-coder** beat the stock team by **+29.9 points**: net repair 82.8% vs 52.9% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-25T22:03:17+00:00.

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
| Net repair | 52.9% | **82.8%** (+29.9) |
| Problems fixed | 63 / 87 | 78 / 87 |
| Clean cells broken | 17 | 6 |
| Cells exactly right (reference) | 84.2% | 94.1% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 1 |
| Rows a model lost or garbled (kept as-is) | 10 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 90 |
| Request seconds (including failures) | 75.7 | 102.3 |
| Requests | 14 | 147 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 27.4 | 83.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 21.4%, amount 100.0%, category 68.2%, note 62.5%

Repair rate per column, yours: date 100.0%, vendor 92.9%, amount 100.0%, category 72.7%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 147 |
| Errors | 0 | 0 |
| Prompt tokens | 19938 | 65794 |
| Completion tokens | 6764 | 11986 |
| Avg gateway latency (ms) | 5372 | 657 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5-coder:1.5b | 3 | 3 | 3.2 | 0 | 0 |
| junk-again | qwen2.5-coder:1.5b | 1 | 1 | 0.6 | 0 | 0 |
| sweep | qwen2.5-coder:1.5b | 4 | 61 | 7.8 | 1 | 0 |
| sweep-again | qwen2.5-coder:1.5b | 4 | 51 | 6.6 | 1 | 0 |
| amount | qwen2.5-coder:1.5b | 11 | 51 | 9.7 | 1 | 0 |
| vendor-keep | qwen2.5-coder:1.5b | 2 | 37 | 6.8 | 0 | 0 |
| vendor-fix | qwen2.5-coder:1.5b | 14 | 14 | 7.6 | 0 | 0 |
| category | qwen2.5-coder:1.5b | 51 | 51 | 29.0 | 0 | 0 |
| date | qwen2.5-coder:1.5b | 6 | 51 | 17.6 | 0 | 0 |
| note | qwen2.5-coder:1.5b | 51 | 51 | 13.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 544 | 434 | 1.3% | 3.1% | ollama: 3 |
| junk-again | 182 | 77 | 0.3% | 0.6% | ollama: 1 |
| sweep | 4312 | 975 | 6.8% | 7.6% | ollama: 4 |
| sweep-again | 3730 | 828 | 5.9% | 6.5% | ollama: 4 |
| amount | 7445 | 1145 | 11.0% | 9.5% | ollama: 11 |
| vendor-keep | 2435 | 910 | 4.3% | 6.6% | ollama: 2 |
| vendor-fix | 5497 | 865 | 8.2% | 7.5% | ollama: 14 |
| category | 20913 | 3352 | 31.2% | 28.4% | ollama: 51 |
| date | 5249 | 2391 | 9.8% | 17.2% | ollama: 6 |
| note | 15487 | 1009 | 21.2% | 13.0% | ollama: 51 |

Most request time: **category** (28.4%). Most tokens: **category** (31.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5-coder:1.5b` d7372fd82851
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-coder.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `94760f7d0dc4`, stock `13571dac3037`.
