# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+43.5 points**: net repair 98.9% vs 55.4% on 50 rows (59 messy, 92 problems), preset `medium`. Generated 2026-11-28T13:43:18+00:00.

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
| Net repair | 55.4% | **98.9%** (+43.5) |
| Problems fixed | 59 / 92 | 91 / 92 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 83.6% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 3 | 6 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 86 |
| Request seconds (including failures) | 81.3 | 140.7 |
| Requests | 12 | 144 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.7 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 84.6%, vendor 28.6%, amount 90.9%, category 63.0%, note 55.6%

Repair rate per column, yours: date 92.3%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 144 |
| Errors | 0 | 0 |
| Prompt tokens | 17816 | 64550 |
| Completion tokens | 7133 | 12442 |
| Avg gateway latency (ms) | 6735 | 931 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 2.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 58 | 6.3 | 3 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.0 | 3 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 34 | 5.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 13.6 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.4 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 183 | 0.5% | 1.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4169 | 788 | 6.4% | 4.5% | ollama: 4 |
| sweep-again | 3907 | 715 | 6.0% | 4.3% | ollama: 5 |
| amount | 7002 | 1056 | 10.5% | 6.2% | ollama: 10 |
| vendor-keep | 2431 | 742 | 4.1% | 4.0% | ollama: 3 |
| vendor-fix | 6318 | 1094 | 9.6% | 9.6% | ollama: 16 |
| category | 20534 | 2949 | 30.5% | 27.3% | ollama: 50 |
| date | 4824 | 2045 | 8.9% | 16.6% | ollama: 5 |
| note | 15193 | 2870 | 23.5% | 26.0% | ollama: 50 |

Most request time: **category** (27.3%). Most tokens: **category** (30.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=547456 PRESET=medium ROWS=50 make fight`. Messy file sha256 `250bcd473274`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
