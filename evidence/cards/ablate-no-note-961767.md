# Fight card: Otari Fight Night

**ablate-no-note** beat the stock team by **+28.9 points**: net repair 88.9% vs 60.0% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-26T02:22:28+00:00.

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
| Net repair | 60.0% | **88.9%** (+28.9) |
| Problems fixed | 59 / 90 | 81 / 90 |
| Clean cells broken | 5 | 1 |
| Cells exactly right (reference) | 84.4% | 96.0% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 19 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 31 | 75 |
| Request seconds (including failures) | 78.3 | 100.2 |
| Requests | 13 | 95 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 31.1 | 30.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.3%, vendor 22.2%, amount 100.0%, category 52.2%, note 87.5%

Repair rate per column, yours: date 95.7%, vendor 100.0%, amount 100.0%, category 100.0%, note 0.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 95 |
| Errors | 0 | 0 |
| Prompt tokens | 18932 | 49321 |
| Completion tokens | 6897 | 9359 |
| Avg gateway latency (ms) | 5990 | 1020 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 4 | 4 | 2.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 5.8 | 7 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.5 | 10 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.7 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 4.8 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.5 | 1 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 177 | 1.5% | 2.3% | ollama: 4 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 773 | 8.6% | 5.8% | ollama: 4 |
| sweep-again | 3901 | 710 | 7.9% | 5.5% | ollama: 5 |
| amount | 6996 | 1057 | 13.7% | 8.7% | ollama: 10 |
| vendor-keep | 2563 | 646 | 5.5% | 4.8% | ollama: 3 |
| vendor-fix | 5511 | 963 | 11.0% | 11.9% | ollama: 14 |
| category | 20533 | 2984 | 40.1% | 37.5% | ollama: 50 |
| date | 4823 | 2049 | 11.7% | 23.4% | ollama: 5 |

Most request time: **category** (37.5%). Most tokens: **category** (40.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6463
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-note.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `32c5ab3aac32`, stock `13571dac3037`.
