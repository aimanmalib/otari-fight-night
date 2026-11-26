# Repeats lab, for the duplicate check of teams/no-vote-fallback.yml. Runs only its `pair-split` route and the
# `repeats-*` map stages with the referee's own Runner, message, parse, merge and drop rules, straight to Ollama.
# Rows: ROWS=50, preset medium, junk rows removed and every vendor set to its clean name, i.e. the state after
# the junk and vendor stages when those are right. Score: duplicate copies kept, real ids lost, rows left out of
# replies, drops the referee refused, seconds, largest total_tokens of one request.
# usage: repeats_lab.py <team.yml> <seeds> <reps> <label> <model> <prompt.md> [passes]
# passes > 1 repeats the route and its repeats stages under new names (a second look at the same slices).
import sys, os, json, random, time, hashlib, dataclasses
from collections import Counter
from pathlib import Path
import httpx
sys.path.insert(0, ".")
from fightnight.corrupt import make_golden, corrupt
from fightnight.pipeline import run_team
from fightnight.team import load_team, Team
from fightnight.otari import ChatResult
from fightnight.referee import load_sample

base = load_team(sys.argv[1]); seeds = [int(x) for x in sys.argv[2].split(",")]; reps = int(sys.argv[3])
label, model, prompt = sys.argv[4], sys.argv[5], Path(sys.argv[6])
stages = []
for s in base.stages:
    if s.name == "pair-split":
        stages.append(s)
    elif s.name.startswith("repeats-"):
        stages.append(dataclasses.replace(s, model=model, prompt=prompt))
passes = int(sys.argv[7]) if len(sys.argv) > 7 else 1
one = list(stages)
for p in range(2, passes + 1):
    sfx = f"-{p}"
    stages += [dataclasses.replace(s, name=s.name + sfx, to={k: v + sfx for k, v in s.to.items()}) if s.type == "route"
               else dataclasses.replace(s, name=s.name + sfx) for s in one]
team = Team(name="repeats-lab", stages=stages, path=Path("lab.yml"), sha256="lab")
maxtok = [0]

def chat(model, messages, max_tokens):
    t0 = time.perf_counter()
    r = httpx.post("http://localhost:11434/v1/chat/completions", json={"model": model.split(":", 1)[1], "messages": messages, "max_tokens": max_tokens, "temperature": 0.1}, timeout=120).json()
    u = r.get("usage") or {}
    maxtok[0] = max(maxtok[0], u.get("total_tokens", 0))
    return ChatResult(r["choices"][0]["message"]["content"] or "", u.get("prompt_tokens", 0), u.get("completion_tokens", 0), time.perf_counter() - t0, None, "ollama", model)

sample = load_sample()
runs = []
for seed in seeds:
    g = make_golden(50, random.Random(seed)); m = corrupt(g, random.Random(seed + 1), "medium")
    G = {r["id"]: r for r in g}
    rows = [dict(r, vendor=G[r["id"]]["vendor"]) for r in m if str(r.get("id", "")).strip()]
    extra = sum(n - 1 for n in Counter(r["id"] for r in rows).values() if n > 1)
    for k in range(reps):
        t0 = time.perf_counter()
        cleaned, st = run_team(team, [dict(r) for r in rows], sample, chat, lambda c: None)
        kept = sum(n - 1 for n in Counter(r["id"] for r in cleaned).values() if n > 1)
        lost = len({r["id"] for r in rows}) - len({r["id"] for r in cleaned})
        rec = dict(seed=seed, rep=k, dup_copies=extra, dup_kept=kept, ids_lost=lost, unparsed=sum(s.unparsed for s in st),
                   refused=sum(s.refused_drops for s in st), sec=round(time.perf_counter() - t0, 1))
        runs.append(rec); print(json.dumps(rec), flush=True)
summ = dict(label=label, model=model, passes=passes, prompt=f"{prompt.name} ({hashlib.sha256(prompt.read_bytes()).hexdigest()[:12]})",
            runs_n=len(runs), maxtok=maxtok[0], **{k: sum(r[k] for r in runs) for k in ("dup_copies", "dup_kept", "ids_lost", "unparsed", "refused")},
            sec_total=round(sum(r["sec"] for r in runs), 1), runs=runs)
print("SUMMARY " + json.dumps({k: v for k, v in summ.items() if k != "runs"}), flush=True)
if os.environ.get("LAB_OUT"):
    open(os.environ["LAB_OUT"], "a").write(json.dumps(summ) + "\n")
