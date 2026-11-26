# Fight card: Otari Fight Night

**ablate-no-amount** beat the stock team by **+26.1 points**: net repair 78.3% vs 52.2% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-26T01:35:33+00:00.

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
| Net repair | 52.2% | **78.3%** (+26.1) |
| Problems fixed | 52 / 92 | 72 / 92 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 82.4% | 92.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 95 |
| Request seconds (including failures) | 74.1 | 129.0 |
| Requests | 12 | 132 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.0 | 26.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 33.3%, amount 72.2%, category 37.9%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 0.0%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 132 |
| Errors | 0 | 0 |
| Prompt tokens | 17450 | 56755 |
| Completion tokens | 6567 | 11424 |
| Avg gateway latency (ms) | 6140 | 943 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.2 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 6.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 12.0 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.1 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.7% | 2.7% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3994 | 833 | 7.1% | 4.8% | ollama: 4 |
| sweep-again | 3911 | 760 | 6.9% | 4.6% | ollama: 5 |
| vendor-keep | 2553 | 819 | 4.9% | 4.8% | ollama: 3 |
| vendor-fix | 5532 | 983 | 9.6% | 9.3% | ollama: 14 |
| category | 20547 | 2945 | 34.5% | 28.8% | ollama: 50 |
| date | 4837 | 2081 | 10.1% | 18.4% | ollama: 5 |
| note | 15209 | 2683 | 26.2% | 26.6% | ollama: 50 |

Most request time: **category** (28.8%). Most tokens: **category** (34.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6136
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-amount.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `9f4a4ee9d33b`, stock `13571dac3037`.
