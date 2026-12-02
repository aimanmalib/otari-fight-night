# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+43.0 points**: net repair 98.9% vs 55.9% on 50 rows (71 messy, 93 problems), preset `medium`. Generated 2026-12-02T15:57:50+00:00.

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
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 55.9% | **98.9%** (+43.0) |
| Problems fixed | 53 / 93 | 92 / 93 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 83.6% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 36 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 83 |
| Request seconds (including failures) | 90.7 | 175.4 |
| Requests | 15 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.0 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.2%, vendor 25.0%, amount 81.0%, category 35.3%, note 25.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 15 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 21715 | 107146 |
| Completion tokens | 7827 | 14274 |
| Avg gateway latency (ms) | 6008 | 620 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 3.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 69 | 8.2 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.7 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 34 | 34 | 14.8 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.4 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.9 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 38.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 348 | 221 | 0.5% | 1.7% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 5207 | 1000 | 5.1% | 4.7% | ollama: 5 |
| sweep-again | 4126 | 760 | 4.0% | 3.6% | ollama: 5 |
| amount | 23493 | 1604 | 20.7% | 10.1% | ollama: 50 |
| vendor-keep | 7660 | 1493 | 7.5% | 8.4% | ollama: 34 |
| vendor-fix | 6300 | 1054 | 6.1% | 7.6% | ollama: 16 |
| category | 20507 | 2864 | 19.2% | 21.0% | ollama: 50 |
| date | 24339 | 2467 | 22.1% | 21.8% | ollama: 50 |
| note | 15166 | 2811 | 14.8% | 21.0% | ollama: 50 |

Most request time: **date** (21.8%). Most tokens: **date** (22.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=1491 PRESET=medium ROWS=50 make fight`. Messy file sha256 `9a22475cb158`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
