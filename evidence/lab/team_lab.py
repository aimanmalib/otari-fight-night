# Team lab. Runs a whole team file (no stock team, no gateway, no card) with the referee's own Runner, message,
# parse, merge and drop rules, straight to Ollama, and grades the output with the referee's own grade().
# Used to measure a team before it gets a full fight. Run from the root of a kit checkout with Ollama on
# localhost:11434. Prints one JSON line per seed and a SUMMARY line; LAB_OUT=<file> also appends the summary there.
# usage: team_lab.py <team.yml> <seeds comma separated> <label>
import sys, os, json, random, time
from collections import Counter
import httpx
sys.path.insert(0, ".")
from fightnight.corrupt import make_golden, corrupt
from fightnight.grade import grade
from fightnight.pipeline import run_team
from fightnight.team import load_team
from fightnight.otari import ChatResult
from fightnight.referee import load_sample

team = load_team(sys.argv[1]); seeds = [int(x) for x in sys.argv[2].split(",")]; label = sys.argv[3]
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
    t0 = time.perf_counter()
    cleaned, st = run_team(team, [dict(r) for r in m], sample, chat, lambda c: None)
    gr = grade(g, m, cleaned)
    extra = sum(n - 1 for n in Counter(r["id"] for r in m if r["id"]).values() if n > 1)
    rec = dict(seed=seed, net=round(gr.repair_pct, 2), fixed=gr.fixed, broken=gr.broken, problems=gr.problems,
               dup_copies=extra, dup_kept=gr.dup_kept, junk_kept=gr.junk_kept, dropped=gr.dropped,
               refused=sum(s.refused_drops for s in st), failed=sum(s.failed_requests for s in st),
               unparsed={s.name: s.unparsed for s in st if s.unparsed}, per_column=gr.per_column,
               sec=round(time.perf_counter() - t0, 1))
    runs.append(rec); print(json.dumps(rec), flush=True)
summ = dict(label=label, team=team.name, sha=team.sha256[:12], seeds=seeds, maxtok=maxtok[0],
            net_mean=round(sum(r["net"] for r in runs) / len(runs), 2),
            **{k: sum(r[k] for r in runs) for k in ("broken", "dup_copies", "dup_kept", "junk_kept", "dropped", "refused", "failed")},
            sec_total=round(sum(r["sec"] for r in runs), 1), runs=runs)
print("SUMMARY " + json.dumps({k: v for k, v in summ.items() if k != "runs"}), flush=True)
if os.environ.get("LAB_OUT"):
    open(os.environ["LAB_OUT"], "a").write(json.dumps(summ) + "\n")
