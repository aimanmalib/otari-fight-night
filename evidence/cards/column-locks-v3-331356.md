# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+34.0 points**: net repair 99.0% vs 65.0% on 50 rows (58 messy, 100 problems), preset `medium`. Generated 2026-11-27T07:30:19+00:00.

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
| Net repair | 65.0% | **99.0%** (+34.0) |
| Problems fixed | 68 / 100 | 99 / 100 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 84.8% | 99.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 57 | 92 |
| Request seconds (including failures) | 118.9 | 235.1 |
| Requests | 12 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 33.7 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.0%, vendor 23.8%, amount 95.0%, category 70.4%, note 55.6%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 95.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 17416 | 65331 |
| Completion tokens | 6848 | 12222 |
| Avg gateway latency (ms) | 9802 | 1527 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.9 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 11.9 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 11.5 | 1 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 17.3 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 33 | 8.8 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 24.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 64.0 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 35.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 60.6 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4310 | 818 | 6.6% | 5.1% | ollama: 4 |
| sweep-again | 4155 | 745 | 6.3% | 4.9% | ollama: 5 |
| amount | 7005 | 1059 | 10.4% | 7.3% | ollama: 10 |
| vendor-keep | 2387 | 619 | 3.9% | 3.8% | ollama: 3 |
| vendor-fix | 6705 | 1186 | 10.2% | 10.4% | ollama: 17 |
| category | 20545 | 2957 | 30.3% | 27.2% | ollama: 50 |
| date | 4835 | 2037 | 8.9% | 15.1% | ollama: 5 |
| note | 15213 | 2763 | 23.2% | 25.8% | ollama: 50 |

Most request time: **category** (27.2%). Most tokens: **category** (30.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7426
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/column-locks-v3.yml SEED=331356 PRESET=medium ROWS=50 make fight`. Messy file sha256 `96736067e223`. Team file sha256 `a0837c4fb13f`, stock `13571dac3037`.
