# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+27.5 points**: net repair 95.6% vs 68.1% on 50 rows (60 messy, 91 problems), preset `medium`. Generated 2026-12-02T08:41:01+00:00.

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
| Net repair | 68.1% | **95.6%** (+27.5) |
| Problems fixed | 66 / 91 | 89 / 91 |
| Clean cells broken | 4 | 2 |
| Cells exactly right (reference) | 88.4% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 6 | 16 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 31 | 79 |
| Request seconds (including failures) | 87.8 | 147.4 |
| Requests | 12 | 186 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 35.3 | 32.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.6%, vendor 31.2%, amount 100.0%, category 68.4%, note 71.4%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 71.4%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 186 |
| Errors | 0 | 0 |
| Prompt tokens | 17915 | 81746 |
| Completion tokens | 7715 | 12108 |
| Avg gateway latency (ms) | 7276 | 731 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.8 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 5.8 | 11 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 6.1 | 5 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.2 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 37 | 9.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 11.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.1 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 182 | 53 | 0.3% | 0.5% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4234 | 683 | 5.2% | 3.9% | ollama: 4 |
| sweep-again | 3985 | 685 | 5.0% | 4.1% | ollama: 5 |
| amount | 7018 | 1061 | 8.6% | 6.2% | ollama: 10 |
| vendor-keep | 2622 | 764 | 3.6% | 6.6% | ollama: 3 |
| vendor-fix | 5120 | 898 | 6.4% | 7.8% | ollama: 13 |
| category | 20544 | 2964 | 25.0% | 25.9% | ollama: 50 |
| date | 22834 | 2477 | 27.0% | 22.3% | ollama: 50 |
| note | 15207 | 2523 | 18.9% | 22.7% | ollama: 50 |

Most request time: **category** (25.9%). Most tokens: **date** (27.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=639674 PRESET=medium ROWS=50 make fight`. Messy file sha256 `bc1e9ee052d9`. Team file sha256 `afb649d56e1e`, stock `13571dac3037`.
