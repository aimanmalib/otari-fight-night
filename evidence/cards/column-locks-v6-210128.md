# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+31.0 points**: net repair 100.0% vs 69.0% on 50 rows (51 messy, 87 problems), preset `medium`. Generated 2026-12-02T15:44:34+00:00.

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
| Net repair | 69.0% | **100.0%** (+31.0) |
| Problems fixed | 61 / 87 | 87 / 87 |
| Clean cells broken | 1 | 0 |
| Cells exactly right (reference) | 89.2% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 52 | 100 |
| Request seconds (including failures) | 68.6 | 171.7 |
| Requests | 11 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 35.8 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 78.3%, vendor 50.0%, amount 100.0%, category 56.0%, note 75.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 11 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 15964 | 104723 |
| Completion tokens | 5966 | 14478 |
| Avg gateway latency (ms) | 6193 | 618 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 2.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 50 | 6.4 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.7 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 40 | 40 | 23.7 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 10 | 10 | 8.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.4 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 183 | 0.3% | 1.3% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3875 | 758 | 3.9% | 3.7% | ollama: 4 |
| sweep-again | 4131 | 760 | 4.1% | 3.7% | ollama: 5 |
| amount | 23499 | 1375 | 20.9% | 10.3% | ollama: 50 |
| vendor-keep | 9029 | 2660 | 9.8% | 13.8% | ollama: 40 |
| vendor-fix | 3941 | 686 | 3.9% | 5.2% | ollama: 10 |
| category | 20524 | 2901 | 19.7% | 21.8% | ollama: 50 |
| date | 24364 | 2476 | 22.5% | 19.7% | ollama: 50 |
| note | 15188 | 2679 | 15.0% | 20.5% | ollama: 50 |

Most request time: **category** (21.8%). Most tokens: **date** (22.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=210128 PRESET=medium ROWS=50 make fight`. Messy file sha256 `56445189df77`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
