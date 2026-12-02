# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+49.0 points**: net repair 100.0% vs 51.0% on 50 rows (61 messy, 100 problems), preset `medium`. Generated 2026-12-02T14:51:17+00:00.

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
| Net repair | 51.0% | **100.0%** (+49.0) |
| Problems fixed | 56 / 100 | 100 / 100 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 80.4% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 7 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 55 | 89 |
| Request seconds (including failures) | 75.4 | 180.0 |
| Requests | 13 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 26.4 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.9%, vendor 17.6%, amount 86.4%, category 46.7%, note 41.7%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 18582 | 106571 |
| Completion tokens | 6472 | 14366 |
| Avg gateway latency (ms) | 5759 | 629 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 1.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 7.9 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.8 | 1 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 16.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 33 | 33 | 19.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 17.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 38.3 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 34.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 38.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 358 | 81 | 0.4% | 0.7% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4408 | 863 | 4.4% | 4.4% | ollama: 4 |
| sweep-again | 4137 | 745 | 4.0% | 3.8% | ollama: 5 |
| amount | 23505 | 1404 | 20.6% | 9.3% | ollama: 50 |
| vendor-keep | 7425 | 2039 | 7.8% | 10.7% | ollama: 33 |
| vendor-fix | 6710 | 1105 | 6.5% | 9.5% | ollama: 17 |
| category | 20508 | 2833 | 19.3% | 21.3% | ollama: 50 |
| date | 24343 | 2466 | 22.2% | 19.1% | ollama: 50 |
| note | 15177 | 2830 | 14.9% | 21.2% | ollama: 50 |

Most request time: **category** (21.3%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=597492 PRESET=medium ROWS=50 make fight`. Messy file sha256 `38d2026cc869`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
