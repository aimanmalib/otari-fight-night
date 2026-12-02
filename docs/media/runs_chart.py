"""Draw docs/media/runs.svg: every 50-row GPU run of the final team.yml, team against stock.

Reads the Runs table of evidence/EXPERIMENTS.md, so the picture always matches the log.
Usage (from the repo root): python3 docs/media/runs_chart.py [team-sha]
"""
import pathlib
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SHA = sys.argv[1] if len(sys.argv) > 1 else "34bffa95d455"
SETS = {  # from the Deviations of 2026-12-02 in EXPERIMENTS.md (seeds of the final file's runs)
    "kit's seed": {"12345"},
    # the five seeds of its own comparison, then fifteen drawn after it was final (draws 43 to 47, 49 to 53, 61 to 65)
    "held-out": {"139109", "946521", "530926", "248155", "573080", "705397", "673575", "597492", "888083", "141893",
                 "496649", "182484", "365634", "210128", "292320", "230155", "995201", "82511", "104166",
                 "897269"},
    "stress": {"16771", "1491", "4419", "8063", "18698"},  # worst cases of the generator (Pre-registration table)
    "other entrants' seed": {"20261120", "20261128", "4242", "777"},  # seeds other public entries of the jam report
    "fresh kit clone": {"247739"},
}
# GPU runs only: the CPU-only run is a measurement of a slow machine, listed apart in README Limits.
SKIP_PREFIX = "cpu-only"
# Colours: surface and inks from pipeline.svg; the two series checked with the dataviz palette validator (dark mode).
SURFACE, INK, MUTED, GRID = "#12261F", "#F4F1EA", "#8FA79C", "#2A4038"
STOCK, TEAM = "#3F97D9", "#D4892A"
W, TOP, ROW, LEFT, RIGHT = 1200, 150, 26, 250, 1040


def runs():
    out = []
    for line in (ROOT / "evidence/EXPERIMENTS.md").read_text().splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 14 or not cells[1].startswith("20") or SHA not in cells[3] or cells[5] != "50" \
                or cells[2].startswith(SKIP_PREFIX):
            continue
        team, stock = (float(x.strip(" %")) for x in cells[6].split("/"))
        seed = cells[4]
        kind = next((k for k, v in SETS.items() if seed in v), "new seed")
        for tag, nth in (("-r2", "2nd"), ("-r3", "3rd")):
            if cells[2].endswith(tag):
                kind += f", {nth} run"
        out.append((seed, kind, team, stock))
    order = list(SETS) + ["new seed"]
    return sorted(out, key=lambda r: (order.index(r[1].split(",")[0]), r[1]))


def x(pct):
    return LEFT + (RIGHT - LEFT) * pct / 100


def svg(rows):
    h = TOP + ROW * len(rows) + 70
    deltas = [t - s for _, _, t, s in rows]
    summary = (f"{len(rows)} runs: mean delta +{statistics.mean(deltas):.1f}, lowest +{min(deltas):.1f}, "
               f"highest +{max(deltas):.1f} points")
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" '
         f'aria-label="Net repair of the final team against the stock team in every 50-row run. {summary}.">',
         f'<rect width="{W}" height="{h}" rx="16" fill="{SURFACE}"/>',
         '<g font-family="Geist, Inter, system-ui, sans-serif">',
         f'<text x="40" y="52" font-size="22" font-weight="700" fill="{INK}">Every run of the final team.yml</text>',
         f'<text x="40" y="78" font-size="14" fill="{MUTED}">Net repair, 50 rows, preset medium, one laptop, Ollama on the GPU. {summary}.</text>',
         f'<circle cx="46" cy="106" r="6" fill="{SURFACE}" stroke="{STOCK}" stroke-width="2.5"/>'
         f'<text x="60" y="111" font-size="14" fill="{INK}">stock team (same file, same run)</text>',
         f'<rect x="300" y="100" width="12" height="12" rx="2" fill="{TEAM}"/>'
         f'<text x="320" y="111" font-size="14" fill="{INK}">column-locks (team.yml)</text>',
         f'<text x="{RIGHT + 30}" y="{TOP - 16}" font-size="13" fill="{MUTED}">delta</text>']
    for pct in range(0, 101, 20):
        p.append(f'<line x1="{x(pct):.1f}" y1="{TOP - 8}" x2="{x(pct):.1f}" y2="{TOP + ROW * len(rows)}" stroke="{GRID}"/>')
        p.append(f'<text x="{x(pct):.1f}" y="{TOP + ROW * len(rows) + 22}" font-size="12" fill="{MUTED}" '
                 f'text-anchor="middle">{pct} %</text>')
    for i, (seed, kind, team, stock) in enumerate(rows):
        y = TOP + ROW * i + ROW / 2
        best = team - stock == max(deltas)
        p.append(f'<text x="40" y="{y + 5:.1f}" font-size="13" fill="{INK}">{seed}</text>')
        p.append(f'<text x="110" y="{y + 5:.1f}" font-size="13" fill="{MUTED}">{kind}</text>')
        p.append(f'<line x1="{x(stock):.1f}" y1="{y:.1f}" x2="{x(team):.1f}" y2="{y:.1f}" stroke="{MUTED}" '
                 f'stroke-width="2" stroke-linecap="round"/>')
        p.append(f'<circle cx="{x(stock):.1f}" cy="{y:.1f}" r="6" fill="{SURFACE}" stroke="{STOCK}" stroke-width="2.5">'
                 f'<title>{seed}: stock {stock:.1f} %</title></circle>')
        p.append(f'<rect x="{x(team) - 6:.1f}" y="{y - 6:.1f}" width="12" height="12" rx="2" fill="{TEAM}" '
                 f'stroke="{SURFACE}" stroke-width="2"><title>{seed}: team {team:.1f} %</title></rect>')
        weight = ' font-weight="700"' if best else ""
        p.append(f'<text x="{RIGHT + 30}" y="{y + 5:.1f}" font-size="13" fill="{INK}"{weight}>+{team - stock:.1f}</text>')
    p.append(f'<text x="40" y="{h - 18}" font-size="12" fill="{MUTED}">Source: Runs table of evidence/EXPERIMENTS.md '
             f'(team sha256 {SHA}). Drawn by docs/media/runs_chart.py.</text>')
    p.append("</g></svg>")
    return "\n".join(p) + "\n"


if __name__ == "__main__":
    rows = runs()
    (ROOT / "docs/media/runs.svg").write_text(svg(rows))
    print(len(rows), "runs")
