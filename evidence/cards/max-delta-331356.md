# Fight card: Otari Fight Night

**max-delta** beat the stock team by **+29.0 points**: net repair 99.0% vs 70.0% on 50 rows (58 messy, 100 problems), preset `medium`. Generated 2026-11-25T22:30:18+00:00.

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
| Team file | `teams/stock.yml` | `teams/max-delta.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b`, `qwen2.5:1.5b` |
| Net repair | 70.0% | **99.0%** (+29.0) |
| Problems fixed | 74 / 100 | 99 / 100 |
| Clean cells broken | 4 | 0 |
| Cells exactly right (reference) | 86.8% | 99.6% |
| Duplicates kept | 1 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 2 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 65 | 92 |
| Request seconds (including failures) | 78.1 | 137.2 |
| Requests | 12 | 142 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 36.3 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.0%, vendor 33.3%, amount 95.0%, category 81.5%, note 66.7%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 95.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 142 |
| Errors | 0 | 0 |
| Prompt tokens | 17412 | 64307 |
| Completion tokens | 6908 | 12109 |
| Avg gateway latency (ms) | 6468 | 920 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.9 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 3 | 57 | 7.1 | 1 | 0 |
| sweep-again | qwen2.5:1.5b | 4 | 50 | 6.1 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 2 | 33 | 4.7 | 1 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 14.5 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.3 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.9 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 176 | 38 | 0.3% | 0.7% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 3907 | 801 | 6.2% | 5.2% | ollama: 3 |
| sweep-again | 3703 | 758 | 5.8% | 4.4% | ollama: 4 |
| amount | 7005 | 1059 | 10.6% | 6.5% | ollama: 10 |
| vendor-keep | 2218 | 622 | 3.7% | 3.5% | ollama: 2 |
| vendor-fix | 6705 | 1186 | 10.3% | 10.5% | ollama: 17 |
| category | 20545 | 2900 | 30.7% | 26.8% | ollama: 50 |
| date | 4835 | 2037 | 9.0% | 17.0% | ollama: 5 |
| note | 15213 | 2708 | 23.5% | 25.4% | ollama: 50 |

Most request time: **category** (26.8%). Most tokens: **category** (30.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/max-delta.yml SEED=331356 PRESET=medium ROWS=50 make fight`. Messy file sha256 `96736067e223`. Team file sha256 `575b7c3cbb11`, stock `13571dac3037`.
