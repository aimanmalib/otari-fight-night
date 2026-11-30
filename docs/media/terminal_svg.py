"""Draw docs/media/fight-terminal.svg from the saved terminal output of a recorded fight.

Usage (from the repo root):
  python3 docs/media/terminal_svg.py evidence/cards/column-locks-v2-12345.terminal.txt "TEAM=team.yml SEED=12345 ROWS=50 make fight"

Every line is printed as the terminal printed it, except runs of per-request lines of one stage: the first request of each
stage is kept and the rest are folded into one marked line that says how many were left out. The full output stays in the
.terminal.txt file next to the card.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
# Colours: the same surface and inks as pipeline.svg and runs.svg.
SURFACE, INK, MUTED, ACCENT = "#12261F", "#F4F1EA", "#8FA79C", "#E8A23A"
W, LINE, TOP, FONT = 1255, 20, 58, 14
REQUEST = re.compile(r"^  (stock|team): (\S+) \S+ request \d+,")


def fold(lines):
    """Keep the first request line of each stage; replace the rest with one marked line."""
    out, i = [], 0
    while i < len(lines):
        m = REQUEST.match(lines[i])
        if not m:
            out.append((lines[i], "plain"))
            i += 1
            continue
        j = i
        while j < len(lines) and (n := REQUEST.match(lines[j])) and n.groups() == m.groups():
            j += 1
        out.append((lines[i], "request"))
        if j - i > 1:
            more = j - i - 1
            out.append((f"  ⋮ {more} more {m.group(2)} request{'s' if more > 1 else ''} (left out here)", "fold"))
        i = j
    return out


def style(text, kind):
    if kind == "fold":
        return MUTED, "400", ' font-style="italic"'
    if text.startswith(("docker ", "uv run", " Container", "[+]")) or text.startswith("  stock:"):
        return MUTED, "400", ""
    if re.match(r"^  (stock|team) \(", text):
        return INK, "700", ""
    if " net repair " in text and " points." in text:
        return ACCENT, "700", ""
    return INK, "400", ""


def svg(lines, command, source):
    rows = fold(lines)
    h = TOP + LINE * (len(rows) + 1) + 40
    result = next(t for t, _ in rows if t.endswith(" points."))
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" '
         f'aria-label="Terminal output of the headline fight on the entrant laptop: {html.escape(result)}">',
         f'<rect width="{W}" height="{h}" rx="12" fill="{SURFACE}"/>',
         f'<circle cx="22" cy="20" r="5.5" fill="{ACCENT}"/><circle cx="40" cy="20" r="5.5" fill="{MUTED}"/>'
         f'<circle cx="58" cy="20" r="5.5" fill="{MUTED}" opacity=".5"/>',
         f'<text x="{W - 24}" y="24" text-anchor="end" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" '
         f'font-size="12" fill="{MUTED}">WSL2 · RTX 3060 Laptop 6 GB · Ollama 0.40.18 · Otari 0.54.0</text>',
         f'<g font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" font-size="{FONT}" '
         'xml:space="preserve" style="white-space:pre">',
         f'<text x="24" y="{TOP}" fill="{ACCENT}" font-weight="700">$ {html.escape(command)}</text>']
    for k, (text, kind) in enumerate(rows, start=1):
        fill, weight, extra = style(text, kind)
        p.append(f'<text x="24" y="{TOP + LINE * k}" fill="{fill}" font-weight="{weight}"{extra}>{html.escape(text)}</text>')
    p.append(f'</g><text x="24" y="{h - 16}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" '
             f'font-size="12" fill="{MUTED}">Full output: {html.escape(source)}. Drawn by docs/media/terminal_svg.py.</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


if __name__ == "__main__":
    src = pathlib.Path(sys.argv[1])
    text = src.read_text().splitlines()
    rel = src.resolve().relative_to(ROOT).as_posix()
    (ROOT / "docs/media/fight-terminal.svg").write_text(svg(text, sys.argv[2], rel))
    print(len(fold(text)), "lines drawn from", len(text))
