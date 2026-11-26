# Fight card: Otari Fight Night

**rulebook** beat the stock team by **+5.7 points**: net repair 65.5% vs 59.8% on 50 rows (63 messy, 87 problems), preset `medium`. Generated 2026-11-26T00:33:59+00:00.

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
| Team file | `teams/stock.yml` | `teams/rulebook.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 59.8% | **65.5%** (+5.7) |
| Problems fixed | 65 / 87 | 68 / 87 |
| Clean cells broken | 13 | 11 |
| Cells exactly right (reference) | 86.3% | 86.8% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 11 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 47 | 39 |
| Request seconds (including failures) | 76.4 | 79.2 |
| Requests | 14 | 19 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 31.0 | 33.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 91.7%, vendor 21.4%, amount 100.0%, category 63.6%, note 87.5%

Repair rate per column, yours: date 79.2%, vendor 57.1%, amount 100.0%, category 77.3%, note 62.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 19 |
| Errors | 0 | 0 |
| Prompt tokens | 19941 | 21738 |
| Completion tokens | 6710 | 6975 |
| Avg gateway latency (ms) | 5420 | 4134 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| clean | qwen2.5:3b | 13 | 63 | 43.7 | 4 | 0 |
| check | qwen2.5:3b | 6 | 53 | 35.5 | 1 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| clean | 13172 | 3892 | 59.4% | 55.2% | ollama: 13 |
| check | 8566 | 3083 | 40.6% | 44.9% | ollama: 6 |

Most request time: **clean** (55.2%). Most tokens: **clean** (59.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 3540
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/rulebook.yml SEED=886617 PRESET=medium ROWS=50 make fight`. Messy file sha256 `c4a0adc9d0e5`. Team file sha256 `9c749c558a82`, stock `13571dac3037`.
