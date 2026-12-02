# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+54.1 points**: net repair 97.6% vs 43.5% on 50 rows (60 messy, 85 problems), preset `medium`. Generated 2026-12-02T14:46:58+00:00.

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
| Net repair | 43.5% | **97.6%** (+54.1) |
| Problems fixed | 49 / 85 | 83 / 85 |
| Clean cells broken | 12 | 0 |
| Cells exactly right (reference) | 81.2% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 91 |
| Request seconds (including failures) | 82.5 | 175.8 |
| Requests | 12 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 22.5 | 33.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 18.8%, amount 100.0%, category 45.0%, note 54.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 81.8%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 17744 | 106120 |
| Completion tokens | 7186 | 14501 |
| Avg gateway latency (ms) | 6832 | 618 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 7.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.6 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 35 | 35 | 18.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.1 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 34.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 40.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.2% | 0.3% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4400 | 893 | 4.4% | 4.2% | ollama: 4 |
| sweep-again | 4139 | 760 | 4.1% | 3.7% | ollama: 5 |
| amount | 23506 | 1420 | 20.7% | 10.0% | ollama: 50 |
| vendor-keep | 7899 | 1988 | 8.2% | 10.4% | ollama: 35 |
| vendor-fix | 5903 | 1037 | 5.8% | 7.2% | ollama: 15 |
| category | 20529 | 2977 | 19.5% | 21.7% | ollama: 50 |
| date | 24372 | 2476 | 22.3% | 19.8% | ollama: 50 |
| note | 15196 | 2912 | 15.0% | 22.8% | ollama: 50 |

Most request time: **note** (22.8%). Most tokens: **date** (22.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=673575 PRESET=medium ROWS=50 make fight`. Messy file sha256 `b11c2180822e`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
