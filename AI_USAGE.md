# Use of AI in this entry

Short version: a coding agent (Claude Code) read the kit, joined the kit history, wrote the README and the first team and prompts, and
ran the fights on my laptop over SSH. It will also run the tuning fights. The held-out seeds and the rule for picking the team were
committed before the team's first fight. The video will be my own screen recording with my own voice. The three feedback answers will be
mine.

## What the agent does

| Work | Who | Allowed by |
|---|---|---|
| `team.yml`, `teams/*.yml`, `prompts/` | coding agent | the kit's `AGENTS.md` ("What you may edit") and the event's AI policy |
| Fights on the laptop, copying cards and logs into `evidence/` | coding agent, over SSH to my laptop | same |
| Column lab runs on the laptop (`evidence/lab/lab.py`, results in `evidence/LAB.md`) | coding agent, over SSH to my laptop | same |
| `README.md`, `AI_USAGE.md`, `evidence/*.md`, the drafts of `SUBMISSION.md` sections 1 and 2 | coding agent | `AGENTS.md`: the agent may draft `SUBMISSION.md` |
| Diagrams in `docs/media/` | coding agent, drawn as plain SVG by hand-written code, no image generator | same |
| Terminal screenshot in `docs/media/` | rendered from the real terminal recording of a fight on my laptop | same |

## What the agent does not do

- It does not write or draft the three feedback answers. The event says entrants answer those themselves.
- It does not appear in the video. The event says the video cannot use AI: it is my own screen recording with my own voice, with no
  cloned voice, generated captions or generated visuals.
- It does not edit the referee (`fightnight/`), the stock team, the data generator or the gateway config.
- It does not put dataset ids or rows from the hidden clean file into any prompt.
- Every model call in a fight goes to Ollama on my laptop through the Otari gateway; no hosted model is used by the team.

## Models used inside the fights

Only public Ollama tags, pulled unchanged. Each fight card records every model's digest. The kit's baseline, `qwen2.5:3b`, has digest
`357c53fb659c` on my laptop, matching the kit's requirement.
