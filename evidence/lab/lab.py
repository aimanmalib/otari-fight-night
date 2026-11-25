# Column lab. One single-model `vote` stage sent straight to Ollama (no gateway, no fight), using the referee's own
# user message, max_tokens, temperature, parse and merge, scored cell by cell against the generator's clean rows.
# Optional route simulation: rows whose column value, stripped, is in a names file skip the fixer (as `route` does)
# and optionally go to a second "keep" prompt instead. Rows are the first copy of each id with junk removed, i.e.
# the state after the junk and duplicate passes. Run from the root of a kit checkout with Ollama on localhost:11434.
# Prints one JSON line per configuration; set LAB_OUT=<file> to also append it there. See evidence/LAB.md.
# usage: lab.py <model> <col> <prompt.md> <batch> <seeds> [--route names.txt] [--keep model:prompt.md:batch]
#        [--clean amount,vendor] [--show N] [--label L]
import sys, json, random, time, hashlib, os
import httpx
sys.path.insert(0, ".")
from fightnight.corrupt import make_golden, corrupt
from fightnight.pipeline import parse_rows, _merge, _public, MAX_TOKENS_PER_ROW

a = sys.argv
model, col, prompt, batch = a[1], a[2], a[3], int(a[4])
seeds = [int(x) for x in a[5].split(",")]
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
show = int(opt("--show", 0)); label = opt("--label", "")
names = set(open(opt("--route")).read().split("\n")) if "--route" in a else None
keep = opt("--keep")

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()[:12]
tot = dict(dirty=0, fixed=0, clean=0, broken=0, lost=0, rows=0, sec=0.0, req=0, maxtot=0, routed=0)

def ask(mdl, system, b):
    copies = [dict(r) for r in b]
    user = "Rows:\n" + json.dumps([_public(r) for r in copies], ensure_ascii=False) + "\n\nReturn the corrected rows as a JSON array of objects with the same keys and every value as a string" + f', changing only "{col}"' + "."
    t0 = time.perf_counter()
    resp = httpx.post("http://localhost:11434/v1/chat/completions", json={"model": mdl, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}], "max_tokens": MAX_TOKENS_PER_ROW * len(b) + 200, "temperature": 0.1}, timeout=120).json()
    tot["sec"] += time.perf_counter() - t0; tot["req"] += 1
    u = resp.get("usage") or {}; tot["maxtot"] = max(tot["maxtot"], u.get("total_tokens", 0))
    answered, applied = _merge(copies, parse_rows(resp["choices"][0]["message"]["content"] or ""))
    return [str(x.get(col, "")) if ok else None for x, ok in zip(answered, applied)]

def run(mdl, system, rows, G, n):
    for i in range(0, len(rows), n):
        b = rows[i:i + n]
        for r, new in zip(b, ask(mdl, system, b)):
            gold = G[r["id"]][col]; tot["rows"] += 1
            if new is None: tot["lost"] += 1; new = r[col]
            if r[col] != gold:
                tot["dirty"] += 1; tot["fixed"] += new == gold
                if new != gold and tot.setdefault("shown", 0) < show: tot["shown"] += 1; print(f"   MISS {r[col]!r} -> {new!r} (want {gold!r})")
            else:
                tot["clean"] += 1; tot["broken"] += new != gold
                if new != gold and tot.setdefault("shown", 0) < show: tot["shown"] += 1; print(f"   BROKE {r[col]!r} -> {new!r}")

system = open(prompt).read().strip()
for seed in seeds:
    g = make_golden(50, random.Random(seed)); m = corrupt(g, random.Random(seed + 1), "medium")
    G = {r["id"]: r for r in g}; seen, rows = set(), []
    for r in m:  # state after junk + duplicate passes: first copy of each id
        if not r["id"] or r["id"] in seen: continue
        seen.add(r["id"]); rows.append(dict(r))
    for c in (opt("--clean", "") or "").split(","):
        if c:
            for r in rows: r[c] = G[r["id"]][c]
    if names is not None:
        canon = [r for r in rows if r[col].strip() in names]
        rows = [r for r in rows if r[col].strip() not in names]
        tot["routed"] += len(canon)
        if keep:
            km, kp, kb = keep.rsplit(":", 2); run(km, open(kp).read().strip(), canon, G, int(kb))
        else:
            for r in canon:
                gold = G[r["id"]][col]; tot["rows"] += 1
                if r[col] != gold: tot["dirty"] += 1
                else: tot["clean"] += 1
    run(model, system, rows, G, batch)

net = tot["fixed"] - tot["broken"]
rec = dict(label=label, model=model, col=col, prompt=os.path.basename(prompt), prompt_sha=sha(prompt), batch=batch, seeds=seeds,
           route=bool(names), keep=keep, keep_sha=sha(keep.rsplit(":", 2)[1]) if keep else None, **{k: tot[k] for k in ("fixed", "dirty", "broken", "clean", "lost", "rows", "req", "maxtot", "routed")},
           net=net, sec=round(tot["sec"], 1))
print(json.dumps(rec))
if os.environ.get("LAB_OUT"):
    open(os.environ["LAB_OUT"], "a").write(json.dumps(rec) + "\n")
