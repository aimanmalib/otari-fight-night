# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+54.1 points**: net repair 96.5% vs 42.4% on 50 rows (60 messy, 85 problems), preset `medium`. Generated 2026-12-02T09:09:52+00:00.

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
| Net repair | 42.4% | **96.5%** (+54.1) |
| Problems fixed | 53 / 85 | 83 / 85 |
| Clean cells broken | 17 | 1 |
| Cells exactly right (reference) | 80.8% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 2 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 45 | 90 |
| Request seconds (including failures) | 84.2 | 166.9 |
| Requests | 12 | 260 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 22.0 | 33.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 56.2%, vendor 33.3%, amount 95.2%, category 61.5%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 50.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 260 |
| Errors | 0 | 0 |
| Prompt tokens | 17794 | 104469 |
| Completion tokens | 7138 | 13962 |
| Avg gateway latency (ms) | 6918 | 601 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 1 | 1 | 0.7 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 59 | 6.5 | 2 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 50 | 6.5 | 0 | 0 |
| amount | qwen2.5:1.5b | 50 | 50 | 17.0 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 33 | 33 | 16.3 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 17 | 17 | 14.0 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.8 | 0 | 0 |
| date | qwen2.5:3b | 50 | 50 | 33.5 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 34.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 182 | 43 | 0.2% | 0.4% | ollama: 1 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4199 | 818 | 4.2% | 3.9% | ollama: 4 |
| sweep-again | 3896 | 760 | 3.9% | 3.9% | ollama: 5 |
| amount | 23511 | 1505 | 21.1% | 10.2% | ollama: 50 |
| vendor-keep | 7449 | 1747 | 7.8% | 9.8% | ollama: 33 |
| vendor-fix | 6692 | 1109 | 6.6% | 8.4% | ollama: 17 |
| category | 20530 | 2896 | 19.8% | 22.7% | ollama: 50 |
| date | 22822 | 2484 | 21.4% | 20.1% | ollama: 50 |
| note | 15188 | 2600 | 15.0% | 20.7% | ollama: 50 |

Most request time: **category** (22.7%). Most tokens: **date** (21.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=325751 PRESET=medium ROWS=50 make fight`. Messy file sha256 `829ad2a8bc9f`. Team file sha256 `45997c765a7b`, stock `13571dac3037`.
