# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+57.8 points**: net repair 95.6% vs 37.8% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-28T12:33:12+00:00.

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
| Net repair | 37.8% | **95.6%** (+57.8) |
| Problems fixed | 51 / 90 | 88 / 90 |
| Clean cells broken | 17 | 2 |
| Cells exactly right (reference) | 78.0% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 40 | 90 |
| Request seconds (including failures) | 87.9 | 150.0 |
| Requests | 13 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 19.6 | 32.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 69.6%, vendor 22.2%, amount 88.9%, category 34.8%, note 87.5%

Repair rate per column, yours: date 95.7%, vendor 100.0%, amount 94.4%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 19001 | 64947 |
| Completion tokens | 7738 | 12496 |
| Avg gateway latency (ms) | 6723 | 981 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 7.2 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 10.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.5 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 12.2 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 39.5 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 24.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 42.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 177 | 1.2% | 1.7% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4468 | 878 | 6.9% | 4.8% | ollama: 4 |
| sweep-again | 4146 | 760 | 6.3% | 4.3% | ollama: 5 |
| amount | 6996 | 1057 | 10.4% | 6.8% | ollama: 10 |
| vendor-keep | 2563 | 709 | 4.2% | 3.6% | ollama: 3 |
| vendor-fix | 5511 | 963 | 8.4% | 8.2% | ollama: 14 |
| category | 20533 | 2947 | 30.3% | 26.3% | ollama: 50 |
| date | 4823 | 2090 | 8.9% | 16.2% | ollama: 5 |
| note | 15185 | 2915 | 23.4% | 28.1% | ollama: 50 |

Most request time: **note** (28.1%). Most tokens: **category** (30.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7426
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/column-locks-v3.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `a0837c4fb13f`, stock `13571dac3037`.
