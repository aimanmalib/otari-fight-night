# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+39.0 points**: net repair 98.0% vs 59.0% on 50 rows (60 messy, 100 problems), preset `medium`. Generated 2026-12-02T11:15:56+00:00.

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
| Net repair | 59.0% | **98.0%** (+39.0) |
| Problems fixed | 62 / 100 | 98 / 100 |
| Clean cells broken | 3 | 0 |
| Cells exactly right (reference) | 83.6% | 99.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 7 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 27 | 88 |
| Request seconds (including failures) | 78.1 | 165.2 |
| Requests | 12 | 261 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 30.6 | 33.6 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.7%, vendor 45.0%, amount 100.0%, category 37.0%, note 53.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 86.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 261 |
| Errors | 0 | 0 |
| Prompt tokens | 17702 | 104850 |
| Completion tokens | 6713 | 13906 |
| Avg gateway latency (ms) | 6470 | 593 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 2 | 2 | 1.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 58 | 6.5 | 5 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 32 | 32 | 15.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 18 | 18 | 15.3 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.7 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 32.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 358 | 91 | 0.4% | 0.8% | ollama: 2 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4161 | 788 | 4.2% | 3.9% | ollama: 4 |
| sweep-again | 3909 | 760 | 3.9% | 3.8% | ollama: 5 |
| amount | 23523 | 1457 | 21.0% | 10.3% | ollama: 50 |
| vendor-keep | 7233 | 1475 | 7.3% | 9.1% | ollama: 32 |
| vendor-fix | 7088 | 1244 | 7.0% | 9.2% | ollama: 18 |
| category | 20541 | 2904 | 19.7% | 22.2% | ollama: 50 |
| date | 22830 | 2473 | 21.3% | 19.6% | ollama: 50 |
| note | 15207 | 2714 | 15.1% | 21.1% | ollama: 50 |

Most request time: **category** (22.2%). Most tokens: **date** (21.3%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=946521 PRESET=medium ROWS=50 make fight`. Messy file sha256 `451fe786467e`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
