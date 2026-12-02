# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+50.0 points**: net repair 98.9% vs 48.9% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-12-02T16:46:38+00:00.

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
| Net repair | 48.9% | **98.9%** (+50.0) |
| Problems fixed | 58 / 88 | 87 / 88 |
| Clean cells broken | 15 | 0 |
| Cells exactly right (reference) | 83.0% | 99.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 37 | 93 |
| Request seconds (including failures) | 91.9 | 174.0 |
| Requests | 14 | 265 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 25.3 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.7%, vendor 52.4%, amount 94.4%, category 31.6%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 265 |
| Errors | 0 | 0 |
| Prompt tokens | 19889 | 107493 |
| Completion tokens | 8197 | 14896 |
| Avg gateway latency (ms) | 6525 | 616 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 6 | 6 | 8.2 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 57 | 6.7 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.2 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 15.9 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 32 | 32 | 17.0 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 18 | 18 | 14.9 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 35.7 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.0 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 36.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 1066 | 710 | 1.5% | 4.7% | ollama: 6 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4316 | 833 | 4.2% | 3.8% | ollama: 4 |
| sweep-again | 4161 | 760 | 4.0% | 3.6% | ollama: 5 |
| amount | 23529 | 1397 | 20.4% | 9.1% | ollama: 50 |
| vendor-keep | 7221 | 1906 | 7.5% | 9.8% | ollama: 32 |
| vendor-fix | 7097 | 1220 | 6.8% | 8.6% | ollama: 18 |
| category | 20527 | 2830 | 19.1% | 20.5% | ollama: 50 |
| date | 24372 | 2468 | 21.9% | 19.0% | ollama: 50 |
| note | 15204 | 2772 | 14.7% | 20.9% | ollama: 50 |

Most request time: **note** (20.9%). Most tokens: **date** (21.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `f244b6558da5`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
