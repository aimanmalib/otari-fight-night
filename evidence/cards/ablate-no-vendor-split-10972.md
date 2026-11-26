# Fight card: Otari Fight Night

**ablate-no-vendor-split** beat the stock team by **+41.3 points**: net repair 97.8% vs 56.5% on 50 rows (56 messy, 92 problems), preset `medium`. Generated 2026-11-26T01:47:33+00:00.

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
| Team file | `teams/stock.yml` | `teams/ablate-no-vendor-split.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 56.5% | **97.8%** (+41.3) |
| Problems fixed | 56 / 92 | 90 / 92 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 84.0% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 11 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 38 | 84 |
| Request seconds (including failures) | 73.9 | 162.9 |
| Requests | 12 | 175 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 29.3 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.5%, vendor 33.3%, amount 94.4%, category 37.9%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 175 |
| Errors | 0 | 0 |
| Prompt tokens | 17441 | 75273 |
| Completion tokens | 6553 | 13859 |
| Avg gateway latency (ms) | 6124 | 880 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 2.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 6.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 4.6 | 11 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 50 | 50 | 45.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.8 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 183 | 0.4% | 1.2% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3994 | 833 | 5.4% | 3.8% | ollama: 4 |
| sweep-again | 3911 | 595 | 5.1% | 2.9% | ollama: 5 |
| amount | 7006 | 1053 | 9.0% | 5.4% | ollama: 10 |
| vendor-fix | 19654 | 3419 | 25.9% | 27.7% | ollama: 50 |
| category | 20528 | 2930 | 26.3% | 22.6% | ollama: 50 |
| date | 4818 | 2081 | 7.7% | 14.6% | ollama: 5 |
| note | 15190 | 2765 | 20.1% | 21.8% | ollama: 50 |

Most request time: **vendor-fix** (27.7%). Most tokens: **category** (26.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 6658
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/ablate-no-vendor-split.yml SEED=10972 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1098f18a0da0`. Team file sha256 `2a0a12e88a20`, stock `13571dac3037`.
