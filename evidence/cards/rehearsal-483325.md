# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+46.6 points**: net repair 97.7% vs 51.1% on 50 rows (58 messy, 88 problems), preset `medium`. Generated 2026-11-28T13:56:56+00:00.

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
| Net repair | 51.1% | **97.7%** (+46.6) |
| Problems fixed | 48 / 88 | 86 / 88 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 82.8% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 1 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 39 | 93 |
| Request seconds (including failures) | 79.6 | 136.9 |
| Requests | 12 | 143 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 26.5 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 73.7%, vendor 17.6%, amount 100.0%, category 40.0%, note 50.0%

Repair rate per column, yours: date 94.7%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 143 |
| Errors | 0 | 0 |
| Prompt tokens | 17681 | 64100 |
| Completion tokens | 7149 | 12264 |
| Avg gateway latency (ms) | 6600 | 918 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.8 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.2 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 35 | 5.5 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.5 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 22.7 | 1 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 182 | 43 | 0.3% | 0.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4085 | 848 | 6.5% | 5.0% | ollama: 4 |
| sweep-again | 3903 | 760 | 6.1% | 4.5% | ollama: 5 |
| amount | 6998 | 1057 | 10.5% | 6.5% | ollama: 10 |
| vendor-keep | 2502 | 711 | 4.2% | 4.0% | ollama: 3 |
| vendor-fix | 5909 | 1032 | 9.1% | 9.3% | ollama: 15 |
| category | 20533 | 2964 | 30.8% | 27.4% | ollama: 50 |
| date | 4808 | 2001 | 8.9% | 16.6% | ollama: 5 |
| note | 15180 | 2848 | 23.6% | 26.3% | ollama: 50 |

Most request time: **category** (27.4%). Most tokens: **category** (30.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=483325 PRESET=medium ROWS=50 make fight`. Messy file sha256 `89698a0c8e82`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
