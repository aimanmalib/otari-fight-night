<p align="center"><img src="docs/media/logo-512.png" width="112" height="112" alt="Otari Fight Night entry logo"></p>

<h1 align="center">Column Locks · Otari Fight Night</h1>

<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-12261F" alt="License: Apache-2.0"></a> <a href="https://dorahacks.io/hackathon/mozilla-jam-sesh-1"><img src="https://img.shields.io/badge/Mozilla-Otari%20Jam%20Sesh%20%231-E8A23A" alt="Event: Mozilla Otari Jam Sesh #1"></a> <img src="https://img.shields.io/badge/models-local%20Ollama%20only-2F5D4E" alt="Models: local Ollama only"></p>

<p align="center"><b>Small local models that each fix one column, through one gateway, on one laptop.</b> · <i>Model kecil tempatan, setiap satu membaiki satu lajur sahaja.</i><br>
<a href="#run-it">Run it</a> · <a href="#evidence-and-tests">Evidence</a> · <a href="#limits">Limits</a> · <a href="#use-of-ai">Use of AI</a> · <a href="#bahasa-melayu">Bahasa Melayu</a><br>
Built in Malaysia by <a href="https://aimanmalib.com">Aiman Malib</a></p>

---

This repository is my entry for the **Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1!** (Mozilla Otari Jam Sesh #1:
Fight Night, on DoraHacks). It is built on Mozilla.ai's starter kit
[`mozilla-ai/otari-fight-night`](https://github.com/mozilla-ai/otari-fight-night). The kit's own README, with the full rules
of the fight, is kept in [docs/KIT-README.md](docs/KIT-README.md).

## The problem and the approach

A fight hands two teams of local models the same messy spreadsheet of expense rows: dates in mixed formats, vendor names with typos,
amounts with stray symbols, wrong categories, duplicated rows and junk rows. The referee knows the clean file and scores each team by
net repair: dirty cells fixed minus clean cells broken, divided by the number of dirty cells. The headline is how far a team beats the
kit's stock team on the same file and the same machine.

The stock team asks one model to fix every column of every row at once. My plan is the opposite: split the job so that each stage
owns exactly one column and may not touch any other, and deal with junk and duplicates in their own stages first. A small model that
only has to fix dates has less to get wrong, and a stage that cannot see the amount column cannot break it. Every call still goes
through the Otari gateway to Ollama on the same laptop, so the card can show where the time and tokens went, stage by stage.

![How a fight runs: a seeded messy CSV goes to both teams, every model call goes through the Otari gateway to local Ollama, and the referee writes the fight card](docs/media/pipeline.svg)

## Where the entry stands today

| Part | State |
|---|---|
| Kit history | Joined: the referee commit `c90c3df` from the kit's `main` is an ancestor of this repo's `main`, so a card made here can pass the organizers' `check-card` |
| Team (`team.yml` + `prompts/`) | Second version: `column-locks` v2 ([teams/column-locks.yml](teams/column-locks.yml), prompts in [prompts/column-locks/](prompts/column-locks/)), chosen from three candidates on the five tuning seeds. Junk rows and duplicate copies are removed first, then one stage per column; a `route` sends vendor names that are already right to a stage that may only trim spaces. Two models (`qwen2.5:1.5b` and `qwen2.5:3b`, 2.92 GB). Not final: the stress and held-out seeds come next |
| Fight cards | One smoke run of the kit's default team (below), three fights of the first version, 15 fights of three candidate teams and five of v2, all listed in [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md). One candidate fight broke the 3,300-token request limit; it is listed and kept apart in [evidence/over-limit/](evidence/over-limit/) |
| Column lab | 67 single-column runs on the five tuning seeds, straight to Ollama, in [evidence/LAB.md](evidence/LAB.md). The first 56 pick a model, batch size and prompt per column; runs 57 to 67 test whether one model, or one under 1 GB, can do every column |
| `SUBMISSION.md` | The kit's form. Section 2 opens with a note on the card's refused-deletes row; the rest is filled from the final run, not before |

## A real fight on this laptop

The screenshot below is the terminal of a short real fight (`ROWS=20`, seed 12345) run on my laptop before any team change: the kit's
default team against the stock team, both on `qwen2.5:3b`. They drew at 50.0 % net repair. It is here to show the loop and the
machine, not a result. The card and the request log of this run are in
[evidence/cards/kit-default-12345-rows20.md](evidence/cards/kit-default-12345-rows20.md).

![Terminal output of a real ROWS=20 fight on the entrant's laptop: stock 50.0 % against the kit's default team 50.0 %](docs/media/fight-terminal.svg)

Machine on the card: Windows laptop with WSL2, Intel i7-10870H, 12 GB RAM as reported inside WSL2, Nvidia RTX 3060 Laptop GPU (6 GB),
Ollama 0.40.18, Otari 0.54.0.

## Run it

You need Docker, [Ollama](https://ollama.com) running on the host with `qwen2.5:3b` pulled, and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/aimanmalib/otari-fight-night.git
cd otari-fight-night
ROWS=20 make fight                                   # quick loop, about a minute on a laptop GPU
TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight   # the scored configuration
make check-card CARD=evidence/cards/<card>.json      # the organizers' card check
```

`make fight` starts the Otari gateway in Docker, generates the messy file from the seed, runs the stock team and `team.yml`, and writes
`fight-card.md`, `fight-card.json` and `fight-log.jsonl`. Details and troubleshooting are in [docs/KIT-README.md](docs/KIT-README.md).

## How the job will be judged, and where to look

| Criterion (from the event page) | Where it will be shown |
|---|---|
| Beat the stock team | `SUBMISSION.md` with the final card pasted, and a table of every seed run in [the experiments log](evidence/EXPERIMENTS.md) |
| Architecture story | `SUBMISSION.md` section 2: one stage per column, and what each stage changed in the log |
| Pound for pound | net repair per GB and seconds, straight from the card |
| Show and tell | a screen recording of a fight with my own voice |
| Friction log | my own answers to the three feedback questions |

## Evidence and tests

- Every fight that is run for this entry is recorded in [the experiments log](evidence/EXPERIMENTS.md), with its card and request
  log copied into `evidence/cards/`. No run is left out.
- Referee check, measured on 25 Nov 2026: the smoke-run card above, checked with `fight.py check-card` in a fresh clone of the kit,
  passed the referee-commit check (`c90c3df` is on the kit's `main`) and failed only on the row count (20 rows; the scored
  configuration is 50). The final card will be a 50-row run.
- Every request the team sends must stay under 3,300 tokens (prompt plus completion), with at most 20 rows per batch, because Ollama's
  default context is 4096 tokens and a longer request is cut without an error. The request log of each recorded run is checked for this.
- Prompt and batch changes are tried one column at a time in [the column lab](evidence/LAB.md) before any full fight. The lab
  script ([evidence/lab/lab.py](evidence/lab/lab.py)) uses the referee's own row generator, parser and merge, and every lab run
  is kept in [evidence/lab/results.jsonl](evidence/lab/results.jsonl).
- Tuning seeds and held-out seeds are fixed in the experiments log before the team's first fight. The held-out seeds are not
  used until the team is chosen.

## Limits

- The team is measured on the five tuning seeds only, the same seeds its configuration was tuned on. The stress and held-out seeds have not been run with it, so nothing on this page claims a final result yet.
- One fight is a noisy measurement: the stock team's score on the same seed changes from run to run. The final write-up will show
  several stock reruns on one seed so the delta can be read against that spread.
- Everything is measured on one laptop with a 6 GB GPU. The organizers rerun the top entries on their own 16 GB machine with their own
  secret seed, and that rerun decides.
- The referee, the stock team, the data generator and the gateway config are the kit's files and are not modified here.

## Use of AI

A coding agent (Claude Code) read the kit, joined the kit history, wrote this README and the first team and prompts, and ran the fights on my laptop over SSH.
It will also run the tuning fights. The held-out seeds and the rule for picking the team were committed before the team's first fight. The video will be my own screen recording with my own voice. The three feedback answers will be mine. Details:
[AI_USAGE.md](AI_USAGE.md).

## License

Apache-2.0, the same as the starter kit. See [LICENSE](LICENSE).

## Bahasa Melayu

Repo ini ialah penyertaan saya untuk Mozilla Otari Jam Sesh #1: Fight Night. Dua pasukan model tempatan membaiki fail CSV belanja
yang sama, dan pengadil kit mengira berapa sel kotor yang dibaiki tolak sel bersih yang dirosakkan. Rancangan saya: setiap peringkat
model membaiki satu lajur sahaja. Hari ini sejarah kit sudah digabung dan satu larian ujian kit lalai direkod; pasukan sendiri belum
ditulis.
