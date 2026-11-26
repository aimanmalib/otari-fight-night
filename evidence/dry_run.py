"""Dry run of a team file with a perfect fake model: no network, no Ollama. Uses the referee code of the repo given as argv[1].

Usage, from the repo root: .venv/bin/python -I evidence/dry_run.py "$PWD" "$PWD/team.yml" 40
It checks the plumbing only (junk, duplicates, real rows dropped, rows per request); a perfect model scores 100 %.
"""
import sys, json, random, pathlib
REPO, TEAM, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.path.insert(0, REPO)
from fightnight.team import load_team
from fightnight.pipeline import run_team
from fightnight.otari import ChatResult
from fightnight.corrupt import make_golden, corrupt
from fightnight.grade import grade
team = load_team(TEAM)
def rows_of(messages):
    return json.loads(messages[1]["content"].split("Rows:\n", 1)[1].split("\n\nReturn", 1)[0])
maxrows = [0]
def mk(G):
    def chat(model, messages, max_tokens):
        sysm = messages[0]["content"]
        rows = rows_of(messages); maxrows[0] = max(maxrows[0], len(rows))
        if sysm.startswith("Every row you receive is junk"):
            out = [dict(r, drop=True) for r in rows]
        elif sysm.startswith("You mark rows for the duplicate"):
            out = [{"id": r["id"], "drop": True} for r in rows]
        elif sysm.startswith("You look for rows that appear twice"):
            n = {}
            for r in rows: n[r["id"]] = n.get(r["id"], 0) + 1
            out = [{"id": i, "drop": True} for i in n if n[i] > 1]
        elif sysm.startswith("You look for repeated ids"):
            n = {}
            for r in rows: n[r["id"]] = n.get(r["id"], 0) + 1
            out = [{"id": r["id"], "drop": n[r["id"]] > 1} for r in rows]
        else:
            col = sysm.split('"')[1]
            out = []
            for r in rows:
                o = {"id": r["id"], col: G[r["id"]][col] if r["id"] in G else r.get(col, "")}
                if col == "date": o["was"] = r.get("date", "")
                out.append(o)
        return ChatResult(content=json.dumps(out), prompt_tokens=1, completion_tokens=1, seconds=0.0, request_id=None, provider="ollama", model=model)
    return chat
rng = random.Random(11)
seeds = [886617, 16771, 1491, 4419, 8063, 18698, 961767, 10972, 331356, 475653] + [rng.randrange(1, 10**6) for _ in range(N)]
tot = dict(extra=0, junk=0, dup=0, junk_kept=0, dropped=0, broken=0); nets = []
for s in seeds:
    g = make_golden(50, random.Random(s)); m = corrupt(g, random.Random(s + 1), "medium")
    G = {r["id"]: r for r in g}
    clean, stats = run_team(team, [dict(r) for r in m], g[:20], mk(G), lambda *a: None)
    gr = grade(g, m, clean)
    ids = [r["id"] for r in m if r["id"]]
    tot["extra"] += len(ids) - len(set(ids)); tot["junk"] += sum(1 for r in m if not r["id"])
    tot["dup"] += gr.dup_kept; tot["junk_kept"] += gr.junk_kept; tot["dropped"] += gr.dropped
    tot["broken"] += gr.broken
    nets.append(gr.repair_pct)
print("team", team.name, "sha", team.sha256[:12], "seeds", len(seeds), "max rows per request", maxrows[0])
print("duplicate copies", tot["extra"], "-> kept", tot["dup"], "| junk rows", tot["junk"], "-> kept", tot["junk_kept"], "| real rows dropped", tot["dropped"], "| broken", tot["broken"])
nn = [x for x in nets if x is not None]
if nn: print("net repair with a perfect model: min %.3f mean %.3f" % (min(nn), sum(nn)/len(nn)))
