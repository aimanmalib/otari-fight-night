# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+46.9 points**: net repair 99.0% vs 52.1% on 50 rows (63 messy, 96 problems), preset `medium`. Generated 2026-12-02T17:12:09+00:00.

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
| Net repair | 52.1% | **99.0%** (+46.9) |
| Problems fixed | 51 / 96 | 95 / 96 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 78.8% | 99.6% |
| Duplicates kept | 3 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 3 | 4 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 90 |
| Request seconds (including failures) | 79.3 | 180.5 |
| Requests | 13 | 265 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 27.0 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 68.0%, vendor 34.8%, amount 87.5%, category 36.0%, note 42.9%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 85.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 265 |
| Errors | 0 | 0 |
| Prompt tokens | 18894 | 108084 |
| Completion tokens | 6974 | 15481 |
| Avg gateway latency (ms) | 6051 | 638 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 6 | 6 | 9.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.6 | 4 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 15.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 30 | 30 | 18.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 20 | 20 | 17.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.1 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 38.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 1065 | 820 | 1.5% | 5.1% | ollama: 6 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4336 | 803 | 4.2% | 3.6% | ollama: 4 |
| sweep-again | 4244 | 775 | 4.1% | 3.5% | ollama: 5 |
| amount | 23557 | 1413 | 20.2% | 8.8% | ollama: 50 |
| vendor-keep | 6786 | 1915 | 7.0% | 10.0% | ollama: 30 |
| vendor-fix | 7907 | 1410 | 7.5% | 9.5% | ollama: 20 |
| category | 20567 | 2834 | 18.9% | 20.0% | ollama: 50 |
| date | 24398 | 2474 | 21.7% | 18.2% | ollama: 50 |
| note | 15224 | 3037 | 14.8% | 21.3% | ollama: 50 |

Most request time: **note** (21.3%). Most tokens: **date** (21.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=82511 PRESET=medium ROWS=50 make fight`. Messy file sha256 `0c137dc83112`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
