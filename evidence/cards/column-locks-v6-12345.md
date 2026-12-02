# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+79.0 points**: net repair 100.0% vs 21.0% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-12-02T11:56:34+00:00.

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
| Net repair | 21.0% | **100.0%** (+79.0) |
| Problems fixed | 41 / 81 | 81 / 81 |
| Clean cells broken | 24 | 0 |
| Cells exactly right (reference) | 75.8% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 95 |
| Request seconds (including failures) | 73.3 | 174.0 |
| Requests | 12 | 262 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 10.9 | 34.2 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 70.0%, vendor 17.6%, amount 84.6%, category 42.9%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 262 |
| Errors | 0 | 0 |
| Prompt tokens | 17570 | 106349 |
| Completion tokens | 6502 | 14749 |
| Avg gateway latency (ms) | 6071 | 621 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.6 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 55 | 7.1 | 0 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 34 | 34 | 20.2 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 16 | 16 | 15.1 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 36.5 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.7 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 33.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 530 | 401 | 0.8% | 2.6% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4164 | 833 | 4.1% | 4.1% | ollama: 4 |
| sweep-again | 4131 | 760 | 4.0% | 3.6% | ollama: 5 |
| amount | 23501 | 1521 | 20.7% | 9.8% | ollama: 50 |
| vendor-keep | 7661 | 2314 | 8.2% | 11.6% | ollama: 34 |
| vendor-fix | 6312 | 1101 | 6.1% | 8.7% | ollama: 16 |
| category | 20515 | 2820 | 19.3% | 21.0% | ollama: 50 |
| date | 24359 | 2483 | 22.2% | 19.3% | ollama: 50 |
| note | 15176 | 2516 | 14.6% | 19.3% | ollama: 50 |

Most request time: **category** (21.0%). Most tokens: **date** (22.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7545
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `34bffa95d455`, stock `13571dac3037`.
