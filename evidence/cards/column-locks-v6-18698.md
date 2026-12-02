# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+43.3 points**: net repair 94.4% vs 51.1% on 50 rows (74 messy, 90 problems), preset `medium`. Generated 2026-12-02T16:11:36+00:00.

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
| Net repair | 51.1% | **94.4%** (+43.3) |
| Problems fixed | 57 / 90 | 86 / 90 |
| Clean cells broken | 11 | 1 |
| Cells exactly right (reference) | 83.1% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 40 | 83 |
| Request seconds (including failures) | 90.4 | 208.3 |
| Requests | 15 | 267 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 26.5 | 32.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 82.4%, vendor 41.7%, amount 100.0%, category 56.5%, note 40.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 93.8%, category 100.0%, note 70.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 15 | 267 |
| Errors | 0 | 0 |
| Prompt tokens | 21581 | 109220 |
| Completion tokens | 7755 | 15575 |
| Avg gateway latency (ms) | 5987 | 727 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 7 | 7 | 7.0 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 5 | 67 | 8.3 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.8 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 18.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 28 | 28 | 37.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 22 | 22 | 19.4 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 36.1 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 1254 | 586 | 1.5% | 3.4% | ollama: 7 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 5131 | 985 | 4.9% | 4.0% | ollama: 5 |
| sweep-again | 4164 | 760 | 3.9% | 3.3% | ollama: 5 |
| amount | 23532 | 1638 | 20.2% | 8.7% | ollama: 50 |
| vendor-keep | 6333 | 1874 | 6.6% | 18.2% | ollama: 28 |
| vendor-fix | 8677 | 1526 | 8.2% | 9.3% | ollama: 22 |
| category | 20551 | 2886 | 18.8% | 17.9% | ollama: 50 |
| date | 24382 | 2486 | 21.5% | 17.3% | ollama: 50 |
| note | 15196 | 2834 | 14.4% | 18.0% | ollama: 50 |

Most request time: **vendor-keep** (18.2%). Most tokens: **date** (21.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=18698 PRESET=medium ROWS=50 make fight`. Messy file sha256 `e4234aff563a`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
