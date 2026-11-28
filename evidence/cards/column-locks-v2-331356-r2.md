# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+30.0 points**: net repair 100.0% vs 70.0% on 50 rows (58 messy, 100 problems), preset `medium`. Generated 2026-11-28T12:44:30+00:00.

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
| Net repair | 70.0% | **100.0%** (+30.0) |
| Problems fixed | 72 / 100 | 100 / 100 |
| Clean cells broken | 2 | 0 |
| Cells exactly right (reference) | 86.8% | 100.0% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 10 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 64 | 84 |
| Request seconds (including failures) | 80.0 | 144.9 |
| Requests | 12 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 36.3 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.0%, vendor 33.3%, amount 95.0%, category 74.1%, note 66.7%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 17415 | 65013 |
| Completion tokens | 6834 | 12234 |
| Avg gateway latency (ms) | 6633 | 961 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.1 | 6 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 52 | 6.7 | 3 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 33 | 5.5 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 15.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 39.4 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 25.8 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4114 | 728 | 6.3% | 4.2% | ollama: 4 |
| sweep-again | 4029 | 814 | 6.3% | 4.6% | ollama: 5 |
| amount | 7005 | 1060 | 10.4% | 6.4% | ollama: 10 |
| vendor-keep | 2387 | 683 | 4.0% | 3.8% | ollama: 3 |
| vendor-fix | 6706 | 1187 | 10.2% | 10.4% | ollama: 17 |
| category | 20546 | 2967 | 30.4% | 27.2% | ollama: 50 |
| date | 4836 | 2037 | 8.9% | 17.8% | ollama: 5 |
| note | 15214 | 2720 | 23.2% | 25.1% | ollama: 50 |

Most request time: **category** (27.2%). Most tokens: **category** (30.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=331356 PRESET=medium ROWS=50 make fight`. Messy file sha256 `96736067e223`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
