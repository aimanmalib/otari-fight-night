# Sweep lab. Runs only the duplicate sweep stages with the referee's own Runner,
# message, parse, merge and drop rules, straight to Ollama. Junk rows (empty id) are removed first,
# as the junk stages do in a full fight.
# usage: sweep_lab.py <seeds> <reps> <label> <stage> [<stage> ...]   stage = model:batch:prompt.md
import sys, os, json, random, time, hashlib
from collections import Counter
from pathlib import Path
import httpx
sys.path.insert(0, ".")
from fightnight.corrupt import make_golden, corrupt
from fightnight.pipeline import run_team
from fightnight.team import Stage, Team
from fightnight.otari import ChatResult
from fightnight.referee import load_sample

seeds = [int(x) for x in sys.argv[1].split(",")]; reps = int(sys.argv[2]); label = sys.argv[3]
specs = sys.argv[4:]
stages = []
for i, s in enumerate(specs):
    m, b, p = s.rsplit(":", 2)
    stages.append(Stage(name=f"sweep{i+1}", type="map", model=m, batch=int(b), prompt=Path(p)))
team = Team(name="lab", stages=stages, path=Path("lab.yml"), sha256="lab")
maxtok = [0]

def chat(model, messages, max_tokens):
    t0 = time.perf_counter()
    r = httpx.post("http://localhost:11434/v1/chat/completions", json={"model": model.split(":", 1)[1], "messages": messages, "max_tokens": max_tokens, "temperature": 0.1}, timeout=120).json()
    u = r.get("usage") or {}
    maxtok[0] = max(maxtok[0], u.get("total_tokens", 0))
    return ChatResult(r["choices"][0]["message"]["content"] or "", u.get("prompt_tokens", 0), u.get("completion_tokens", 0), time.perf_counter() - t0, None, "ollama", model)

sample = load_sample()
out = dict(label=label, stages=[f"{s.model}:b{s.batch}:{s.prompt.name}:{hashlib.sha256(s.prompt.read_bytes()).hexdigest()[:12]}" for s in stages], runs=[])
for seed in seeds:
    g = make_golden(50, random.Random(seed)); m = corrupt(g, random.Random(seed + 1), "medium")
    rows = [dict(r) for r in m if str(r.get("id", "")).strip()]
    extra = sum(n - 1 for n in Counter(r["id"] for r in rows).values() if n > 1)
    for k in range(reps):
        calls = []
        t0 = time.perf_counter()
        cleaned, st = run_team(team, [dict(r) for r in rows], sample, chat, calls.append)
        kept = sum(n - 1 for n in Counter(r["id"] for r in cleaned).values() if n > 1)
        lost = len({r["id"] for r in rows}) - len({r["id"] for r in cleaned})
        rec = dict(seed=seed, rep=k, dup_copies=extra, dup_kept=kept, ids_lost=lost, unparsed=[s.unparsed for s in st], rows=[s.rows for s in st], sec=round(time.perf_counter() - t0, 1))
        out["runs"].append(rec); print(json.dumps(rec), flush=True)
out["maxtok"] = maxtok[0]
out["dup_kept_total"] = sum(r["dup_kept"] for r in out["runs"])
out["unparsed_total"] = [sum(r["unparsed"][i] for r in out["runs"]) for i in range(len(stages))]
out["rows_total"] = [sum(r["rows"][i] for r in out["runs"]) for i in range(len(stages))]
out["sec_total"] = round(sum(r["sec"] for r in out["runs"]), 1)
print("SUMMARY " + json.dumps({k: v for k, v in out.items() if k != "runs"}), flush=True)
if os.environ.get("LAB_OUT"):
    open(os.environ["LAB_OUT"], "a").write(json.dumps(out) + "\n")
