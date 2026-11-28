# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+32.0 points**: net repair 99.0% vs 67.0% on 50 rows (58 messy, 100 problems), preset `medium`. Generated 2026-11-28T12:48:20+00:00.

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
| Team file | `teams/stock.yml` | `teams/column-locks-v3.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 67.0% | **99.0%** (+32.0) |
| Problems fixed | 70 / 100 | 99 / 100 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 85.6% | 99.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 58 | 91 |
| Request seconds (including failures) | 80.5 | 146.4 |
| Requests | 12 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 34.7 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.3%, vendor 28.6%, amount 95.0%, category 70.4%, note 55.6%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 95.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 17414 | 65331 |
| Completion tokens | 6847 | 12159 |
| Avg gateway latency (ms) | 6672 | 955 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 7.1 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.5 | 2 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 9.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 33 | 4.8 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 15.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 40.6 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.9 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 38.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.3% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4310 | 818 | 6.6% | 4.9% | ollama: 4 |
| sweep-again | 4155 | 730 | 6.3% | 4.4% | ollama: 5 |
| amount | 7005 | 1059 | 10.4% | 6.2% | ollama: 10 |
| vendor-keep | 2387 | 605 | 3.9% | 3.3% | ollama: 3 |
| vendor-fix | 6705 | 1186 | 10.2% | 10.9% | ollama: 17 |
| category | 20545 | 2957 | 30.3% | 27.7% | ollama: 50 |
| date | 4835 | 2037 | 8.9% | 16.4% | ollama: 5 |
| note | 15213 | 2729 | 23.2% | 26.0% | ollama: 50 |

Most request time: **category** (27.7%). Most tokens: **category** (30.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7426
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/column-locks-v3.yml SEED=331356 PRESET=medium ROWS=50 make fight`. Messy file sha256 `96736067e223`. Team file sha256 `a0837c4fb13f`, stock `13571dac3037`.
