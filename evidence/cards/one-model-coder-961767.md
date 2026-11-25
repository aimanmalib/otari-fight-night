# Fight card: Otari Fight Night

**one-model-coder** beat the stock team by **+43.3 points**: net repair 92.2% vs 48.9% on 50 rows (64 messy, 90 problems), preset `medium`. Generated 2026-11-25T22:14:57+00:00.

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
| Team file | `teams/stock.yml` | `teams/one-model-coder.yml` |
| Models | `qwen2.5:3b` | `qwen2.5-coder:1.5b` |
| Net repair | 48.9% | **92.2%** (+43.3) |
| Problems fixed | 54 / 90 | 83 / 90 |
| Clean cells broken | 10 | 0 |
| Cells exactly right (reference) | 81.6% | 97.2% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 15 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 30 | 90 |
| Request seconds (including failures) | 76.2 | 101.9 |
| Requests | 13 | 143 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 25.3 | 93.1 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.2%, vendor 22.2%, amount 94.4%, category 56.5%, note 62.5%

Repair rate per column, yours: date 100.0%, vendor 94.4%, amount 100.0%, category 82.6%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 143 |
| Errors | 0 | 0 |
| Prompt tokens | 18940 | 64103 |
| Completion tokens | 6797 | 11967 |
| Avg gateway latency (ms) | 5828 | 674 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| junk | qwen2.5-coder:1.5b | 4 | 4 | 3.8 | 0 | 0 |
| junk-again | qwen2.5-coder:1.5b | 1 | 1 | 0.5 | 0 | 0 |
| sweep | qwen2.5-coder:1.5b | 3 | 60 | 7.7 | 0 | 0 |
| sweep-again | qwen2.5-coder:1.5b | 4 | 50 | 6.6 | 0 | 0 |
| amount | qwen2.5-coder:1.5b | 10 | 50 | 9.8 | 0 | 0 |
| vendor-keep | qwen2.5-coder:1.5b | 2 | 36 | 5.9 | 0 | 0 |
| vendor-fix | qwen2.5-coder:1.5b | 14 | 14 | 7.8 | 0 | 0 |
| category | qwen2.5-coder:1.5b | 50 | 50 | 29.1 | 0 | 0 |
| date | qwen2.5-coder:1.5b | 5 | 50 | 17.3 | 0 | 0 |
| note | qwen2.5-coder:1.5b | 50 | 50 | 13.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| junk | 722 | 488 | 1.6% | 3.7% | ollama: 4 |
| junk-again | 182 | 58 | 0.3% | 0.5% | ollama: 1 |
| sweep | 4064 | 981 | 6.6% | 7.5% | ollama: 3 |
| sweep-again | 3694 | 828 | 5.9% | 6.5% | ollama: 4 |
| amount | 6996 | 1145 | 10.7% | 9.6% | ollama: 10 |
| vendor-keep | 2391 | 775 | 4.2% | 5.8% | ollama: 2 |
| vendor-fix | 5511 | 891 | 8.4% | 7.6% | ollama: 14 |
| category | 20533 | 3422 | 31.5% | 28.5% | ollama: 50 |
| date | 4824 | 2369 | 9.5% | 17.0% | ollama: 5 |
| note | 15186 | 1010 | 21.3% | 13.3% | ollama: 50 |

Most request time: **category** (28.5%). Most tokens: **category** (31.5%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5-coder:1.5b` d7372fd82851
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 7248
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=teams/one-model-coder.yml SEED=961767 PRESET=medium ROWS=50 make fight`. Messy file sha256 `03d0e8d901c5`. Team file sha256 `94760f7d0dc4`, stock `13571dac3037`.
