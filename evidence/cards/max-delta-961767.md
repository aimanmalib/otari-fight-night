# Fight card: Otari Fight Night

**max-delta** beat the stock team by **+38.9 points**: net repair 97.8% vs 58.9% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-25T22:07:09+00:00.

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
| Team file | `teams/stock.yml` | `teams/max-delta.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 58.9% | **97.8%** (+38.9) |
| Problems fixed | 56 / 90 | 89 / 90 |
| Clean cells broken | 3 | 1 |
| Cells exactly right (reference) | 85.2% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 19 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 33 | 73 |
| Request seconds (including failures) | 79.9 | 147.2 |
| Requests | 13 | 142 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 30.5 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.2%, vendor 27.8%, amount 100.0%, category 47.8%, note 87.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 94.4%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 142 |
| Errors | 0 | 0 |
| Prompt tokens | 18963 | 63921 |
| Completion tokens | 7018 | 13617 |
| Avg gateway latency (ms) | 6112 | 993 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 3 | 60 | 5.8 | 11 | 0 |
| sweep-again | qwen2.5:1.5b | 4 | 50 | 17.4 | 8 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 36 | 5.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.8 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.2 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 187 | 1.2% | 1.7% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4064 | 711 | 6.2% | 3.9% | ollama: 3 |
| sweep-again | 3694 | 2426 | 7.9% | 11.8% | ollama: 4 |
| amount | 6996 | 1057 | 10.4% | 6.1% | ollama: 10 |
| vendor-keep | 2393 | 671 | 4.0% | 3.5% | ollama: 2 |
| vendor-fix | 5511 | 963 | 8.3% | 8.0% | ollama: 14 |
| category | 20533 | 2937 | 30.3% | 25.3% | ollama: 50 |
| date | 4823 | 2049 | 8.9% | 15.9% | ollama: 5 |
| note | 15185 | 2616 | 23.0% | 23.7% | ollama: 50 |

Most request time: **category** (25.3%). Most tokens: **category** (30.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/max-delta.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `575b7c3cbb11`, stock `13571dac3037`.
