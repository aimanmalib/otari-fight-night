"""What no team can repair, per recorded fight.

For each card, rebuild that seed's golden and messy files with the kit's own public generator (the same calls as
fightnight/referee.make_dataset), check that the messy file's sha256 matches the one printed on the card, and count the
dirty cells whose right value is nowhere in the messy file. Today that is one case: the generator's `blank` step empties
a note, and a note is not derived from any other column, so no team can know it. A blanked category can be recovered
(it follows from the vendor), and so can every other corruption the generator makes.

Dirty cells are counted the way fightnight/grade.py counts them: against the first copy of each id in the messy file.
The highest net repair any team can reach on a file is (dirty - unrecoverable) / dirty, with nothing broken.

Reads only the cards in evidence/cards/ and the generator; it never reads data/ or a golden file written by a fight.

usage, from the repository root:
    uv run python evidence/ceiling.py                 # the runs of the final team.yml (the table in SUBMISSION.md)
    uv run python evidence/ceiling.py <label> ...     # any cards, by file name without .json
"""
from __future__ import annotations

import hashlib
import json
import random
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from fightnight.corrupt import COLUMNS, corrupt, make_golden, write_csv  # noqa: E402

SCORED = ["date", "vendor", "amount", "category", "note"]
CARDS = ROOT / "evidence" / "cards"
FINAL_RUNS = [
    "column-locks-v6-12345", "column-locks-v6-12345-r2", "column-locks-v6-12345-r3", "column-locks-v6-139109",
    "column-locks-v6-946521", "column-locks-v6-530926", "column-locks-v6-248155", "column-locks-v6-573080",
    "column-locks-v6-705397", "column-locks-v6-673575", "column-locks-v6-597492", "column-locks-v6-888083",
    "column-locks-v6-141893", "column-locks-v6-496649", "column-locks-v6-182484", "column-locks-v6-365634",
    "column-locks-v6-210128", "column-locks-v6-292320", "column-locks-v6-16771", "column-locks-v6-1491", "column-locks-v6-4419",
    "column-locks-v6-8063", "column-locks-v6-18698", "rehearsal-247739", "column-locks-v6-20261120", "column-locks-v6-20261128",
    "column-locks-v6-4242", "column-locks-v6-777", "column-locks-v6-230155", "column-locks-v6-995201", "column-locks-v6-82511",
    "column-locks-v6-104166", "column-locks-v6-897269",
]


def dataset(seed: int, rows: int, preset: str) -> tuple[list[dict], list[dict], str]:
    golden = make_golden(rows, random.Random(seed))
    messy = corrupt(golden, random.Random(seed + 1), preset)
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "messy.csv"
        write_csv(p, messy, COLUMNS)
        sha = hashlib.sha256(p.read_bytes()).hexdigest()[:12]
    return golden, messy, sha


def ceiling(golden: list[dict], messy: list[dict]) -> tuple[int, int]:
    first: dict[str, dict] = {}
    for r in messy:
        if r["id"] and r["id"] not in first:
            first[r["id"]] = r
    dirty = unrecoverable = 0
    for g in golden:
        m = first.get(g["id"], g)
        for c in SCORED:
            if (m.get(c) or "") != g[c]:
                dirty += 1
                if c == "note" and (m.get(c) or "").strip() == "" and g[c] != "":
                    unrecoverable += 1
    return dirty, unrecoverable


def main(labels: list[str]) -> int:
    print("| Card | Seed | Dirty cells | Cannot be recovered | Best possible net repair | Team net repair | "
          "Team: recoverable cells fixed | Team: clean cells broken | Stock net repair |")
    print("|---|---|---|---|---|---|---|---|---|")
    tot = {"dirty": 0, "lost": 0, "fixed": 0, "broken": 0, "sfixed": 0, "sbroken": 0}
    for label in labels:
        card = json.loads((CARDS / f"{label}.json").read_text())
        ds = card["dataset"]
        golden, messy, sha = dataset(int(ds["seed"]), int(ds["rows"]), ds["preset"])
        if sha != ds["sha256"]:
            print(f"{label}: messy sha {sha} != card {ds['sha256']}", file=sys.stderr)
            return 1
        dirty, lost = ceiling(golden, messy)
        team, stock = card["team"], card["stock"]
        if team["problems"] != dirty:
            print(f"{label}: {dirty} dirty cells here, {team['problems']} on the card", file=sys.stderr)
            return 1
        best = 100.0 * (dirty - lost) / dirty
        print(f"| `{label}` | {ds['seed']} | {dirty} | {lost} | {best:.1f} % | {team['repair_pct']:.1f} % | "
              f"{team['fixed']} of {dirty - lost} | {team['broken']} | {stock['repair_pct']:.1f} % |")
        for k, v in (("dirty", dirty), ("lost", lost), ("fixed", team["fixed"]), ("broken", team["broken"]),
                     ("sfixed", stock["fixed"]), ("sbroken", stock["broken"])):
            tot[k] += v
    rec = tot["dirty"] - tot["lost"]
    print()
    print(f"{len(labels)} runs: {tot['dirty']} dirty cells, {tot['lost']} of them blanked notes that no team can recover. "
          f"Team: {tot['fixed']} of the {rec} recoverable cells fixed ({100.0 * tot['fixed'] / rec:.1f} %), "
          f"{tot['broken']} clean cells broken. Stock: {tot['sfixed']} fixed, {tot['sbroken']} broken.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or FINAL_RUNS))
