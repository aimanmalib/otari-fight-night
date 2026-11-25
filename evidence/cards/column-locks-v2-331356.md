# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+30.0 points**: net repair 99.0% vs 69.0% on 50 rows (58 messy, 100 problems), preset `medium`. Generated 2026-11-25T23:04:44+00:00.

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
| Net repair | 69.0% | **99.0%** (+30.0) |
| Problems fixed | 72 / 100 | 99 / 100 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 86.4% | 99.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 11 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 72 | 83 |
| Request seconds (including failures) | 76.2 | 136.9 |
| Requests | 12 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 35.8 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.3%, vendor 28.6%, amount 90.0%, category 77.8%, note 66.7%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 95.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 17354 | 64890 |
| Completion tokens | 6771 | 12088 |
| Avg gateway latency (ms) | 6302 | 902 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.2 | 2 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 5.5 | 8 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 33 | 5.1 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 14.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.0 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.2 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4114 | 758 | 6.3% | 4.5% | ollama: 4 |
| sweep-again | 3910 | 640 | 5.9% | 4.0% | ollama: 5 |
| amount | 7005 | 1059 | 10.5% | 6.8% | ollama: 10 |
| vendor-keep | 2387 | 641 | 3.9% | 3.7% | ollama: 3 |
| vendor-fix | 6705 | 1186 | 10.3% | 10.6% | ollama: 17 |
| category | 20545 | 2953 | 30.5% | 27.0% | ollama: 50 |
| date | 4835 | 2037 | 8.9% | 16.9% | ollama: 5 |
| note | 15213 | 2776 | 23.4% | 26.0% | ollama: 50 |

Most request time: **category** (27.0%). Most tokens: **category** (30.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=331356 PRESET=medium ROWS=50 make fight`. Messy file sha256 `96736067e223`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
