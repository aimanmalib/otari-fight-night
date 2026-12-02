# Route lab. Runs a fragment team file (a route and its target stages) through the referee's own run_team, straight to Ollama,
# on the rows a column stage sees in a fight: the first copy of every id, junk rows removed, and the columns named in --clean
# already set to their right value (as the earlier stages leave them). Scores one column cell by cell against the generator.
# usage: route_lab.py <fragment.yml> <seeds> <label> <column> [--clean vendor]   (from the root of a kit checkout)
import sys, os, json, time, hashlib
from pathlib import Path
sys.path.insert(0, "."); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from labkit import chat, messy, MAXTOK
from fightnight.pipeline import run_team
from fightnight.team import load_team
from fightnight.referee import load_sample

frag = Path(sys.argv[1]); seeds = [int(x) for x in sys.argv[2].split(",")]; label = sys.argv[3]; col = sys.argv[4]
clean = sys.argv[sys.argv.index("--clean") + 1].split(",") if "--clean" in sys.argv else []
team = load_team(frag); sample = load_sample()
tot = dict(dirty=0, fixed=0, clean=0, broken=0, lost=0, rows=0, req=0, sec=0.0)
for seed in seeds:
    g, m = messy(seed)
    gold = {r["id"]: r for r in g}
    first = {}
    for r in m:
        i = str(r.get("id", "")).strip()
        if i and i not in first:
            first[i] = dict(r)
    rows = list(first.values())
    for r in rows:
        for c in clean:
            r[c] = gold[r["id"]][c]
    calls = []
    t0 = time.perf_counter()
    out, st = run_team(team, [dict(r) for r in rows], sample, chat, calls.append)
    tot["sec"] += time.perf_counter() - t0; tot["req"] += len(calls); tot["rows"] += len(rows)
    tot["lost"] += sum(s.unparsed for s in st)
    by = {r["id"]: r for r in out}
    for r in rows:
        gv = gold[r["id"]][col]; before = r.get(col) or ""; after = (by.get(r["id"]) or {}).get(col, before) or ""
        if before != gv:
            tot["dirty"] += 1; tot["fixed"] += after == gv
        else:
            tot["clean"] += 1; tot["broken"] += after != gv
rec = dict(label=label, fragment=frag.name, fragment_sha=hashlib.sha256(frag.read_bytes()).hexdigest()[:12], team_sha=team.sha256,
           col=col, set_right=clean, seeds=seeds, net=tot["fixed"] - tot["broken"], maxtot=MAXTOK[0],
           **{k: (round(v, 1) if isinstance(v, float) else v) for k, v in tot.items()})
print(json.dumps(rec))
if os.environ.get("LAB_OUT"):
    open(os.environ["LAB_OUT"], "a").write(json.dumps(rec) + "\n")
