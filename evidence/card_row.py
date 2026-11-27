# One Runs-table row for EXPERIMENTS.md from a recorded fight, plus the request-limit check.
#   python3 evidence/card_row.py evidence/cards/<label>.json [...]
# Reads <label>.json and <label>.log.jsonl next to it. Prints the row, the largest request (prompt + completion
# tokens) and the rows each sweep stage could not read. Exits 1 if any request is over 3,300 tokens or a batch over 20.
import json
import sys
from pathlib import Path

LIMIT_TOKENS, LIMIT_BATCH = 3300, 20


def row(card_path: Path) -> tuple[str, list[str], bool]:
    d = json.loads(card_path.read_text())
    t, s = d["team"], d["stock"]
    label = card_path.name.removesuffix(".json")
    log = card_path.with_name(label + ".log.jsonl")
    reqs = [json.loads(x) for x in log.read_text().splitlines() if x.strip()]
    mine = [r for r in reqs if r["team"] != "stock"]
    biggest = max(r["prompt_tokens"] + r["completion_tokens"] for r in mine)
    widest = max(r["rows_in"] for r in mine)
    ok = biggest <= LIMIT_TOKENS and widest <= LIMIT_BATCH
    when = d["generated_at"][:16].replace("T", " ")
    delta = d["result"]["delta_points"]
    cells = [
        when, label, f"`{t['file']}` (`{t['sha256']}`)", str(d["dataset"]["seed"]), str(d["dataset"]["rows"]),
        f"{t['repair_pct']} % / {s['repair_pct']} %", f"{delta:+.1f}", f"{t['broken']} / {s['broken']}",
        f"{t['dup_kept']} / {t['junk_kept']}", str(t["dropped"]), str(t["failed_requests"]),
        f"{t['seconds']} / {s['seconds']}", f"{t['weights_gb']:.2f}",
    ]
    sweeps = [f"{st['name']} unparsed {st['unparsed']}" for st in t["stages"] if st["name"].startswith("sweep")]
    notes = [f"largest request {biggest:,} tokens, widest batch {widest}"] + sweeps
    return "| " + " | ".join(cells) + " |", notes, ok


def main(paths: list[str]) -> int:
    bad = 0
    for p in paths:
        line, notes, ok = row(Path(p))
        print(line)
        print("  " + "; ".join(notes) + ("" if ok else "  OVER LIMIT"))
        bad += not ok
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
