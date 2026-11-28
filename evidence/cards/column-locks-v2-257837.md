# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+39.0 points**: net repair 93.7% vs 54.7% on 50 rows (58 messy, 95 problems), preset `medium`. Generated 2026-11-28T13:32:27+00:00.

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
| Net repair | 54.7% | **93.7%** (+39.0) |
| Problems fixed | 52 / 95 | 89 / 95 |
| Clean cells broken | 0 | 0 |
| Cells exactly right (reference) | 82.8% | 97.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 10 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 85 |
| Request seconds (including failures) | 77.0 | 140.9 |
| Requests | 12 | 142 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 28.3 | 32.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 77.3%, vendor 55.6%, amount 66.7%, category 29.0%, note 66.7%

Repair rate per column, yours: date 77.3%, vendor 94.4%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 142 |
| Errors | 0 | 0 |
| Prompt tokens | 17575 | 63848 |
| Completion tokens | 6688 | 12498 |
| Avg gateway latency (ms) | 6352 | 955 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 2.3 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 5.8 | 10 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 36 | 5.8 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 14 | 14 | 11.6 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.3 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 39.4 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 172 | 213 | 0.5% | 1.7% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4114 | 698 | 6.3% | 4.1% | ollama: 4 |
| sweep-again | 3917 | 775 | 6.1% | 4.5% | ollama: 5 |
| amount | 7010 | 1059 | 10.6% | 6.3% | ollama: 10 |
| vendor-keep | 2556 | 737 | 4.3% | 4.1% | ollama: 3 |
| vendor-fix | 5517 | 925 | 8.4% | 8.2% | ollama: 14 |
| category | 20530 | 2921 | 30.7% | 26.4% | ollama: 50 |
| date | 4833 | 2031 | 9.0% | 16.6% | ollama: 5 |
| note | 15199 | 3139 | 24.0% | 28.0% | ollama: 50 |

Most request time: **note** (28.0%). Most tokens: **category** (30.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=257837 PRESET=medium ROWS=50 make fight`. Messy file sha256 `3347ad36b50e`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
