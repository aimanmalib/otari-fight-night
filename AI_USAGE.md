# Use of AI in this entry

Short version: a coding agent (Claude Code) read the kit, wrote the prompts and ran the tuning fights on my laptop over SSH. The
holdout seeds and the rule for picking the team were written down before the holdout runs. The video is a live `make fight` run on my laptop, with my own voice. The three feedback answers are mine.

The held-out seeds and the rule for choosing the submitted team are in the Pre-registration section of
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md), committed before the team's first fight; the held-out runs came after the team
was chosen. Every later change to those rules is listed there under Deviations with its date.

## What the agent does

| Work | Who | Allowed by |
|---|---|---|
| `team.yml`, `teams/*.yml`, `prompts/` | coding agent | the kit's `AGENTS.md` ("What you may edit") and the event's AI policy |
| Fights on the laptop, copying cards and logs into `evidence/` | coding agent, over SSH to my laptop | same |
| Column lab runs on the laptop (`evidence/lab/lab.py`, results in `evidence/LAB.md`) | coding agent, over SSH to my laptop | same |
| `README.md`, `AI_USAGE.md`, `evidence/*.md`, `SUBMISSION.md` sections 1 and 2 (the card, the seed table and the team story) | coding agent | `AGENTS.md`: the agent may draft `SUBMISSION.md` |
| Diagrams in `docs/media/` | coding agent, drawn as plain SVG by hand-written code, no image generator; the runs chart is drawn by `docs/media/runs_chart.py` from the Runs table | same |
| Terminal picture in `docs/media/` | drawn by `docs/media/terminal_svg.py` from the saved terminal output of the headline fight on my laptop (`evidence/cards/column-locks-v6-12345-r3.terminal.txt`); runs of per-request lines are folded into one marked line | same |

## What the agent does not do

- It does not write or draft the three feedback answers (`SUBMISSION.md` section 3). The event says entrants answer those themselves.
- The event says the video cannot use AI: it shows a live `make fight` run on my laptop and the voice is my own, with no
  cloned voice, generated captions or generated visuals.
- It does not edit the referee (`fightnight/`), the stock team, the data generator or the gateway config.
- It does not put dataset ids or rows from the hidden clean file into any prompt.
- Every model call in a fight goes to Ollama on my laptop through the Otari gateway; no hosted model is used by the team.

## Models used inside the fights

Only public Ollama tags, pulled unchanged. Each fight card records every model's digest. The kit's baseline, `qwen2.5:3b`, has digest
`357c53fb659c` on my laptop, matching the kit's requirement. The submitted team also uses `qwen2.5:1.5b` (digest `65ec06548149`).
No thinking model, cloud tag, custom Modelfile or change to the Ollama server settings is used. Other public tags were tried in the
column lab and in losing candidate teams; they are listed in [evidence/LAB.md](evidence/LAB.md) and
[evidence/EXPERIMENTS.md](evidence/EXPERIMENTS.md).
