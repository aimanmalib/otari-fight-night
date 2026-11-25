# Fight card: Otari Fight Night

**max-delta** beat the stock team by **+31.6 points**: net repair 94.6% vs 63.0% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-25T22:18:45+00:00.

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
| Net repair | 63.0% | **94.6%** (+31.6) |
| Problems fixed | 63 / 92 | 88 / 92 |
| Clean cells broken | 5 | 1 |
| Cells exactly right (reference) | 86.4% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 13 | 10 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 88 |
| Request seconds (including failures) | 82.6 | 139.7 |
| Requests | 12 | 139 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 32.6 | 32.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 33.3%, amount 94.4%, category 58.6%, note 50.0%

Repair rate per column, yours: date 95.8%, vendor 100.0%, amount 94.4%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 139 |
| Errors | 0 | 0 |
| Prompt tokens | 17376 | 63154 |
| Completion tokens | 7344 | 12295 |
| Avg gateway latency (ms) | 6838 | 947 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 3 | 55 | 5.5 | 10 | 0 |
| sweep-again | qwen2.5:1.5b | 4 | 51 | 6.2 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 10.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 36 | 6.6 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.7% | 2.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3787 | 666 | 5.9% | 4.0% | ollama: 3 |
| sweep-again | 3760 | 773 | 6.0% | 4.4% | ollama: 4 |
| amount | 7006 | 1052 | 10.7% | 7.8% | ollama: 10 |
| vendor-keep | 2373 | 887 | 4.3% | 4.7% | ollama: 2 |
| vendor-fix | 5523 | 974 | 8.6% | 8.5% | ollama: 14 |
| category | 20527 | 2902 | 31.1% | 26.9% | ollama: 50 |
| date | 4817 | 2040 | 9.1% | 16.6% | ollama: 5 |
| note | 15189 | 2681 | 23.7% | 24.5% | ollama: 50 |

Most request time: **category** (26.9%). Most tokens: **category** (31.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/max-delta.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `575b7c3cbb11`, stock `13571dac3037`.
