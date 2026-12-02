# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+28.6 points**: net repair 97.8% vs 69.2% on 50 rows (60 messy, 91 problems), preset `medium`. Generated 2026-12-02T09:05:37+00:00.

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
| Net repair | 69.2% | **97.8%** (+28.6) |
| Problems fixed | 66 / 91 | 89 / 91 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 88.8% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 17 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 89 |
| Request seconds (including failures) | 83.1 | 178.5 |
| Requests | 12 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 35.9 | 33.5 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.1%, vendor 31.2%, amount 95.2%, category 68.4%, note 71.4%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 71.4%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 17919 | 103942 |
| Completion tokens | 7209 | 15179 |
| Avg gateway latency (ms) | 6886 | 628 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 6.8 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 8.0 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 37 | 37 | 28.4 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 13 | 13 | 11.2 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 39.2 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 182 | 53 | 0.2% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4234 | 848 | 4.3% | 3.8% | ollama: 4 |
| sweep-again | 3922 | 973 | 4.1% | 4.5% | ollama: 5 |
| amount | 23536 | 1519 | 21.0% | 9.4% | ollama: 50 |
| vendor-keep | 8368 | 2832 | 9.4% | 15.9% | ollama: 37 |
| vendor-fix | 5118 | 896 | 5.0% | 6.3% | ollama: 13 |
| category | 20543 | 2986 | 19.8% | 21.9% | ollama: 50 |
| date | 22833 | 2471 | 21.2% | 18.6% | ollama: 50 |
| note | 15206 | 2601 | 14.9% | 19.2% | ollama: 50 |

Most request time: **category** (21.9%). Most tokens: **date** (21.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=639674 PRESET=medium ROWS=50 make fight`. Messy file sha256 `bc1e9ee052d9`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
