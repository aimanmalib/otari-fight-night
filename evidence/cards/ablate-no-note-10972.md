# Fight card: Otari Fight Night

**ablate-no-note** beat the stock team by **+28.3 points**: net repair 93.5% vs 65.2% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-26T02:25:36+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-note.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 65.2% | **93.5%** (+28.3) |
| Problems fixed | 63 / 92 | 86 / 92 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 87.2% | 97.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 9 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 44 | 86 |
| Request seconds (including failures) | 81.9 | 103.9 |
| Requests | 12 | 92 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 33.8 | 32.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 83.3%, vendor 33.3%, amount 100.0%, category 58.6%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 0.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 92 |
| Errors | 0 | 0 |
| Prompt tokens | 17378 | 48495 |
| Completion tokens | 7255 | 9605 |
| Avg gateway latency (ms) | 6790 | 1073 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 3.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 4.8 | 9 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.6 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.5 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 320 | 0.8% | 3.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3994 | 833 | 8.3% | 6.0% | ollama: 4 |
| sweep-again | 3911 | 625 | 7.8% | 4.7% | ollama: 5 |
| amount | 7006 | 1053 | 13.9% | 9.2% | ollama: 10 |
| vendor-keep | 2543 | 789 | 5.7% | 5.5% | ollama: 3 |
| vendor-fix | 5523 | 930 | 11.1% | 11.2% | ollama: 14 |
| category | 20528 | 2974 | 40.5% | 37.1% | ollama: 50 |
| date | 4818 | 2081 | 11.9% | 22.9% | ollama: 5 |

Most request time: **category** (37.1%). Most tokens: **category** (40.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6463
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-note.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `32c5ab3aac32`, stock `13571dac3037`.
