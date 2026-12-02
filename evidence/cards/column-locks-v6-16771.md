# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+58.5 points**: net repair 98.9% vs 40.4% on 50 rows (66 messy, 89 problems), preset `medium`. Generated 2026-12-02T15:53:20+00:00.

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
| Net repair | 40.4% | **98.9%** (+58.5) |
| Problems fixed | 57 / 89 | 88 / 89 |
| Clean cells broken | 21 | 0 |
| Cells exactly right (reference) | 80.0% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 91 |
| Request seconds (including failures) | 82.1 | 186.4 |
| Requests | 14 | 269 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 20.9 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.3%, vendor 26.3%, amount 94.4%, category 43.5%, note 66.7%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 269 |
| Errors | 0 | 0 |
| Prompt tokens | 19884 | 107721 |
| Completion tokens | 7095 | 15750 |
| Avg gateway latency (ms) | 5828 | 651 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 10 | 10 | 12.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 56 | 6.7 | 3 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 7.0 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 18.4 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 35 | 35 | 21.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.8 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.2 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 1761 | 1005 | 2.2% | 6.6% | ollama: 10 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4264 | 788 | 4.1% | 3.6% | ollama: 4 |
| sweep-again | 4170 | 760 | 4.0% | 3.7% | ollama: 5 |
| amount | 23539 | 1465 | 20.3% | 9.9% | ollama: 50 |
| vendor-keep | 7915 | 2489 | 8.4% | 11.7% | ollama: 35 |
| vendor-fix | 5931 | 1018 | 5.6% | 6.8% | ollama: 15 |
| category | 20554 | 2911 | 19.0% | 20.3% | ollama: 50 |
| date | 24379 | 2471 | 21.7% | 18.0% | ollama: 50 |
| note | 15208 | 2843 | 14.6% | 19.4% | ollama: 50 |

Most request time: **category** (20.3%). Most tokens: **date** (21.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=16771 PRESET=medium ROWS=50 make fight`. Messy file sha256 `1a071d97408f`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
