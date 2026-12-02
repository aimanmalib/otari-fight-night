# Fight card: Otari Fight Night

**column-locks** beat the stock team by **+36.9 points**: net repair 95.8% vs 58.9% on 50 rows (63 messy, 95 problems), preset `medium`. Generated 2026-12-02T03:56:46+00:00.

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
| Net repair | 58.9% | **95.8%** (+36.9) |
| Problems fixed | 61 / 95 | 91 / 95 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 84.7% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 10 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 62 | 82 |
| Request seconds (including failures) | 82.4 | 139.8 |
| Requests | 13 | 145 |
| Model weights loaded | 1.93 GB | 2.92 GB |
| Net repair per GB | 30.5 | 32.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 81.8%, vendor 6.7%, amount 92.0%, category 56.0%, note 62.5%

Repair rate per column, yours: date 90.9%, vendor 100.0%, amount 96.0%, category 100.0%, note 87.5%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 145 |
| Errors | 0 | 0 |
| Prompt tokens | 18845 | 64657 |
| Completion tokens | 7325 | 12492 |
| Avg gateway latency (ms) | 6305 | 929 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5:3b | 3 | 3 | 4.5 | 0 | 0 |
| junk-again | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| sweep | qwen2.5:1.5b | 4 | 60 | 6.1 | 10 | 0 |
| sweep-again | qwen2.5:1.5b | 5 | 51 | 6.3 | 0 | 0 |
| amount | qwen2.5:1.5b | 10 | 50 | 8.8 | 0 | 0 |
| vendor-keep | qwen2.5:1.5b | 3 | 35 | 5.9 | 0 | 0 |
| vendor-fix | qwen2.5:3b | 15 | 15 | 12.7 | 0 | 0 |
| category | qwen2.5:3b | 50 | 50 | 37.1 | 0 | 0 |
| date | qwen2.5:3b | 5 | 50 | 23.4 | 0 | 0 |
| note | qwen2.5:3b | 50 | 50 | 35.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 524 | 396 | 1.2% | 3.2% | ollama: 3 |
| junk-again | 0 | 0 | 0.0% | 0.0% | n/a |
| sweep | 4272 | 743 | 6.5% | 4.3% | ollama: 4 |
| sweep-again | 3971 | 775 | 6.2% | 4.5% | ollama: 5 |
| amount | 7005 | 1051 | 10.4% | 6.3% | ollama: 10 |
| vendor-keep | 2485 | 761 | 4.2% | 4.2% | ollama: 3 |
| vendor-fix | 5917 | 1025 | 9.0% | 9.1% | ollama: 15 |
| category | 20516 | 2944 | 30.4% | 26.6% | ollama: 50 |
| date | 4799 | 2049 | 8.9% | 16.7% | ollama: 5 |
| note | 15168 | 2748 | 23.2% | 25.0% | ollama: 50 |

Most request time: **category** (26.6%). Most tokens: **category** (30.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=148717 PRESET=medium ROWS=50 make fight`. Messy file sha256 `2493f6d092b5`. Team file sha256 `b9e30f6c4bf1`, stock `13571dac3037`.
