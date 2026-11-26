# Fight card: Otari Fight Night

**ablate-no-junk-again** beat the stock team by **+44.5 points**: net repair 96.7% vs 52.2% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T01:00:30+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-junk-again.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 52.2% | **96.7%** (+44.5) |
| Problems fixed | 57 / 90 | 89 / 90 |
| Clean cells broken | 10 | 2 |
| Cells exactly right (reference) | 83.1% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 29 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 34 | 65 |
| Request seconds (including failures) | 78.8 | 136.4 |
| Requests | 13 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.0 | 33.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.3%, vendor 27.8%, amount 94.4%, category 43.5%, note 87.5%

Repair rate per column, yours: date 95.7%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 18970 | 64506 |
| Completion tokens | 7028 | 12185 |
| Avg gateway latency (ms) | 6025 | 905 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.3 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 6.2 | 7 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 4.6 | 21 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.2 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.5 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 37.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 167 | 1.2% | 1.6% | ollama: 4 |
| sweep | 4272 | 773 | 6.6% | 4.5% | ollama: 4 |
| sweep-again | 3901 | 545 | 5.8% | 3.4% | ollama: 5 |
| amount | 6996 | 1057 | 10.5% | 6.5% | ollama: 10 |
| vendor-keep | 2563 | 664 | 4.2% | 3.8% | ollama: 3 |
| vendor-fix | 5511 | 963 | 8.4% | 8.6% | ollama: 14 |
| category | 20533 | 2938 | 30.6% | 26.8% | ollama: 50 |
| date | 4823 | 2090 | 9.0% | 17.3% | ollama: 5 |
| note | 15185 | 2988 | 23.7% | 27.4% | ollama: 50 |

Most request time: **note** (27.4%). Most tokens: **category** (30.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-junk-again.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `0789eb7997f7`, stock `13571dac3037`.
