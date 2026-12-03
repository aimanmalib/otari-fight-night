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
of the fight, is kept in [docs/KIT-README.md](docs/KIT-README.md). My first commit, `b99a859` (2026-11-25 14:50 UTC), is the kit's
"Use this template" copy with nothing changed (its tree is the same as the kit's `5b04833`); every change after it is mine.

## Judging quick start

1. The card: [SUBMISSION.md](SUBMISSION.md) section 1, with the best (+81.5), mean (+47.7) and lowest (+25.5) delta of the final file's 33 runs.
2. Check it: `make check-card CARD=fight-card.json` prints PASS.
3. Run it yourself: `TEAM=team.yml SEED=<your seed> PRESET=medium ROWS=50 make fight` (about 4 minutes on a laptop GPU).
4. Architecture story: [SUBMISSION.md](SUBMISSION.md) section 2 and [evidence/ABLATION.md](evidence/ABLATION.md).

## The problem and the approach

A fight hands two teams of local models the same messy spreadsheet of expense rows: dates in mixed formats, vendor names with typos,
amounts with stray symbols, wrong categories, duplicated rows and junk rows. The referee knows the clean file and scores each team by
net repair: dirty cells fixed minus clean cells broken, divided by the number of dirty cells. The headline is how far a team beats the
kit's stock team on the same file and the same machine.

The stock team asks one model to fix every column of every row at once. My team does the opposite: split the job so that each stage
owns exactly one column and may not touch any other, and deal with junk and duplicates in their own stages first. A small model that
only has to fix dates has less to get wrong, and a stage that cannot see the amount column cannot break it. Every call still goes
through the Otari gateway to Ollama on the same laptop, so the card can show where the time and tokens went, stage by stage.

![How a fight runs: a seeded messy CSV goes to both teams, every model call goes through the Otari gateway to local Ollama, and the referee writes the fight card](docs/media/pipeline.svg)

## Result

The final `team.yml` (sha256 `34bffa95d455`) beat the stock team in all 33 recorded 50-row GPU runs on 31 seeds: mean delta
**+47.7 points**, lowest **+25.5** (stress seed 4419, where the stock team itself reached 71.7 %), highest **+81.5**. Mean net
repair 98.30 % against 50.62 % for the stock team. In those 33 runs it dropped no real row, kept no duplicate or junk row and had no
failed request, and it broke 2 clean cells where the stock team broke 263. Three of the 33 runs are on seed 12345, where the stock
team is weak; on the twenty held-out seeds alone the mean delta is +44.0. Fifteen of those seeds were drawn after the file was
final: on them the team fixed 1,354 of the 1,358 cells that could be fixed and broke none. On the four seeds other public entries
of this jam report (20261120, 20261128, 4242, 777) it scored 98.9 %, 98.1 %, 100.0 % and 100.0 %, every cell that could be fixed.

Some dirty cells cannot be repaired by any team: the generator blanks a few notes, and a note does not follow from any other
column. Counted with the kit's own generator ([evidence/CEILING.md](evidence/CEILING.md)), the 33 runs had 3,028 dirty cells, 43 of
them blanked notes. The team fixed 2,978 of the other 2,985 (99.8 %) and broke 2 clean cells. The best net repair any team could
reach on those files averages 98.6 %; the team's mean is 98.30 %, and on 28 of the 33 files it reached that best.

The final file is the fourth accepted version, and each step was measured on seeds neither file had seen, under a rule written
down first ([evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), Deviations, 2026-12-02). The last step changed three prompt lines:
the `date` stage got a format guard and both duplicate sweeps ask for one object for every row. On the same five unseen seeds it
reached 98.24 % against 97.96 % for the previous file, lost 3 cells against 4, left 10 sweep rows unread against 39 and kept no
duplicate where the previous file kept two. The steps before it moved `amount` and `vendor-keep` (95.74 % to 97.38 %) and then
`date` (94.50 % to 97.16 %) to one row per request. The first tuned file has 27 runs on 22 seeds (mean delta +43.8).

![Net repair of the final team against the stock team in every 50-row run: the team sits between 94 and 100 percent on every seed, the stock team between 18 and 72 percent](docs/media/runs.svg)

The headline card in [SUBMISSION.md](SUBMISSION.md), also at the repo root as `fight-card.json` and `fight-card.md`, is the best of
those runs: seed 12345, the seed the kit's AGENTS.md uses for the run before submitting, +81.5 (100.0 % against 18.5 %). The stock team
kept three junk rows on that file, so every team's delta is large there; the mean and the lowest sit next to it. The card passed the
organizers' `check-card` in a fresh clone of the kit, and one fight from a fresh clone with only `team.yml` and `prompts/` copied in,
on a seed never used before, won by +52.9.

## How the team works

| Stage | Kind | Model | What it may change |
|---|---|---|---|
| `junk-split` → `junk` (and a second pass) | `route` on `id`, then `map`, 1 row per request | `qwen2.5:3b` | only rows with no id reach it; it marks them `drop` |
| `sweep`, `sweep-again` | `map`, batches of 15 and 12 | `qwen2.5:1.5b` | marks every row `drop`; the referee keeps one copy of each id, so only duplicate copies go |
| `amount` | single-voter `vote`, 1 row per request | `qwen2.5:1.5b` | the amount column only |
| `vendor-split` → `vendor-keep` / `vendor-fix` | `route` on vendor, then `vote`, 1 row per request | `1.5b` (trim spaces) / `3b` | the vendor column only |
| `category`, `date`, `note` | single-voter `vote` | `qwen2.5:3b` | one column each |

A `vote` stage hands the referee one column, and the referee takes only that column from the reply, so the date model cannot break an
amount. Two models, 2.92 GB of weights; every request stays under 3,300 tokens (largest in any run of this team, either file: 2,543), because
Ollama's default context is 4,096 tokens and a longer request is cut without an error. The limit was read with `ollama ps`
(Deviations, 2026-11-25, in [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md#pre-registration)), and the one fight that went over it
is kept apart in [evidence/over-limit/](evidence/over-limit/). The full story, with the stage that made the
difference, is in [SUBMISSION.md](SUBMISSION.md) section 2; the stage-by-stage removals are in [evidence/ABLATION.md](evidence/ABLATION.md).

## A real fight on this laptop

The terminal of the headline fight (seed 12345, 50 rows), drawn from its saved output: the stock team, then each stage of my team, then
the result. Runs of per-request lines are folded into one marked line per stage; the full output is in
[evidence/cards/column-locks-v6-12345-r3.terminal.txt](evidence/cards/column-locks-v6-12345-r3.terminal.txt), next to the card and the
request log of the same run.

![Terminal output of the headline fight on the entrant's laptop: column-locks 100.0 % against stock 18.5 %, +81.5 points](docs/media/fight-terminal.svg)

Machine on every card: Windows laptop with WSL2, Intel i7-10870H, 12 GB RAM as reported inside WSL2, Nvidia RTX 3060 Laptop GPU
(6 GB), Ollama 0.40.18, Otari 0.54.0.

## Run it

You need Docker, [Ollama](https://ollama.com) running on the host with `qwen2.5:3b` and `qwen2.5:1.5b` pulled, and
[uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/aimanmalib/otari-fight-night.git
cd otari-fight-night
ollama pull qwen2.5:3b && ollama pull qwen2.5:1.5b
TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight    # the headline card's configuration, about 4 minutes on a laptop GPU
make check-card CARD=fight-card.json                         # the organizers' card check
```

`make fight` starts the Otari gateway in Docker, generates the messy file from the seed, runs the stock team and `team.yml`, and writes
`fight-card.md`, `fight-card.json` and `fight-log.jsonl`. Your stock score on the same seed will differ from mine: the stock team's net
repair moves from run to run. Details and troubleshooting are in [docs/KIT-README.md](docs/KIT-README.md).

## How the entry will be judged, and where to look

| Criterion (from the event page) | Where it is shown |
|---|---|
| Beat the stock team | [SUBMISSION.md](SUBMISSION.md) section 1: the headline card pasted in full, and every seed the final team ran |
| Architecture story | [SUBMISSION.md](SUBMISSION.md) section 2 and [evidence/ABLATION.md](evidence/ABLATION.md): one stage per column, and what each stage is worth |
| Pound for pound | net repair per GB: 33.7 for this team against 26.2 for the stock team, mean of the 33 runs (34.2 against 9.6 on the headline card); two models, 2.92 GB, and about 2.1 times the stock team's request seconds. [SUBMISSION.md](SUBMISSION.md) section 2 has the measured attempts to make it lighter or faster, and why it still loads two models |
| Show and tell | a screen recording of a fight with my own voice, linked in `SUBMISSION.md` section 4 |
| Friction log | my own answers to the three feedback questions, in `SUBMISSION.md` section 3 |

## Evidence and tests

- [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md): the rules written before the first fight (seed sets, when a change is kept,
  how the submitted team and the headline card are picked), every deviation from them with its date, and one row for every fight run
  for this entry, losing candidates included. Each row's card and request log are in [evidence/cards/](evidence/cards/). No run is
  left out; the one fight that broke the request limit is listed and kept apart in [evidence/over-limit/](evidence/over-limit/).
- [evidence/LAB.md](evidence/LAB.md): single-column lab runs straight to Ollama, used to choose a model, batch size and prompt for
  each column before any full fight. The lab scripts in [evidence/lab/](evidence/lab/) use the referee's own row generator, parser
  and merge.
- [evidence/ABLATION.md](evidence/ABLATION.md): the team with one stage removed at a time, on three tuning seeds.
- [evidence/CEILING.md](evidence/CEILING.md): the dirty cells no team can repair (blanked notes), counted per run with the
  kit's own generator by [evidence/ceiling.py](evidence/ceiling.py), and where the final team still loses cells.
- Referee check: `fight.py check-card` printed PASS for the headline card, the second card and the rehearsal card in a fresh clone
  of the kit on a second machine, and for the rehearsal card in a fresh clone on my laptop, where the team sha computed from the
  copied `team.yml` and `prompts/` was `34bffa95d455`, the sha on the cards.
- Request limit: every request in every recorded log is checked against 3,300 tokens (prompt plus completion) and 20 rows per batch.
- No dataset ids or rows from the hidden clean file are in any prompt; the card's answer-key check says so on every run.

## Limits

- Everything is measured on one laptop with a 6 GB GPU. The organizers rerun the top entries on their own machine with their own
  secret seed, and that rerun decides.
- One fight is a noisy measurement. The headline +81.5 is helped by a weak stock run: on seed 12345 the stock team kept three junk
  rows and scored 18.5 % to 22.2 % over the ten runs recorded here, and three of the final file's 33 runs are on that seed. Read the
  mean on the twenty held-out seeds (+44.0) and the lowest (+25.5, on a stress seed where the stock team reached 71.7 %), not only
  the best.
- The final file has 33 GPU runs on 31 seeds, among them the five stress seeds of the pre-registration (many junk rows, many
  duplicates, swapped rows, many problems): on those it kept no duplicate or junk row, and its lowest net repair was 94.4 %. The
  ablations were run with the first tuned file and not repeated with the final one.
- The team sends 262 requests on the headline seed against 12 for the stock team and spends about 2.3 times the request seconds
  (168 against 73). One row per request is the reason: it is what stops the models copying values between rows, and each step
  towards it cost time (`date`: 6 to 13 seconds more in its paired runs; `amount` and `vendor-keep`: 14.3 % more on average in
  theirs). On a slower machine the one-row-per-request stages (`amount`, `vendor-keep`, `vendor-fix`, `category`, `date`, `note`)
  cost the most time.
- The duplicate guard depends on the sweep replies being readable. The previous file kept duplicate rows in two of its 14 runs when
  both sweeps left the same ids unread; the final file's sweeps ask for one object for every row, left 10 rows unread against 39 on
  the same five seeds and kept no duplicate in its 33 runs, but a run with many unreadable replies could still keep one.
- A slow machine is slower, and that is where one row per request pays. One run of the final file with Ollama on the CPU only (seed
  886617) took 2,507 s of requests instead of about 170 s, but every request came back within the kit's 120 s timeout: 98.9 %, every
  cell that could be fixed, nothing broken, no duplicate or junk row kept. The stock team lost 9 of its 14 requests to that timeout
  and scored 4.6 %. The first tuned file's CPU-only run kept one duplicate, when its first sweep could not read 24 of 60 rows; the
  final file's sweeps left 5 and 2 unread. Both runs are in [evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), outside the GPU runs
  above (`cpu-only-column-locks-v6-886617`, `cpu-only-886617`).
- The date change has a mixed record, and both halves are kept. On 2026-11-30 it was rejected in the column lab on the tuning seeds
  (107 of 111 dates fixed against 109). On 2026-12-02 it was compared again on held-out seeds and accepted. With it the date column
  was repaired 95.2 % to 100 % in the final file's 33 runs; at ten rows per request 75.0 % to 100 % over 27. The lowest column rate
  of the final file is `note` (66.7 % to 100 %), but every note it missed was one the generator had blanked; the cells the team does
  lose are two vendors misspelt in their first letters (and their categories with them), two amounts left with their currency sign
  on swapped rows, two diners' categories written as `entertainment` and one date ([evidence/CEILING.md](evidence/CEILING.md)).
- The referee, the stock team, the data generator and the gateway config are the kit's files and are not modified here.

## Use of AI

A coding agent (Claude Code) read the kit, wrote the prompts and ran the tuning fights on my laptop over SSH. The holdout seeds and the
rule for picking the team were written down before the holdout runs. The video is a live `make fight` run on my laptop, with my own voice. The three
feedback answers are mine. Details: [AI_USAGE.md](AI_USAGE.md).

## License

Apache-2.0, the same as the starter kit. See [LICENSE](LICENSE).

## Bahasa Melayu

Repo ini ialah penyertaan saya untuk Mozilla Otari Hackathon - Developers Wilding Jam Sesh #1 (Fight Night). Dua pasukan model
tempatan membaiki fail CSV perbelanjaan yang sama, dan pengadil kit mengira sel kotor yang dibaiki tolak sel bersih yang dirosakkan.
Pasukan saya memberi setiap peringkat model satu lajur sahaja, satu baris setiap permintaan. Dalam 33 larian 50 baris pada 31 seed,
pasukan akhir mengalahkan pasukan stock dalam setiap larian: purata +47.7 mata, terendah +25.5, tertinggi +81.5, tanpa baris sebenar
dibuang dan tanpa pendua; ia membaiki 2,978 daripada 2,985 sel yang boleh dibaiki. Pada empat seed yang dilaporkan penyertaan awam
lain, ia mencapai 98.9 %, 98.1 %, 100 % dan 100 %. Sepuluh cara untuk menjadikannya lebih ringan atau laju diukur dan direkod;
tiada yang kehilangan sel lebih sedikit, jadi pasukan kekal dua model. Tiga fail sebelumnya ada 14, 14 dan 27 larian lagi. Semua kad dan log ada dalam folder `evidence/`.
