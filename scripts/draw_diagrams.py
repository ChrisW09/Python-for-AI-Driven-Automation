#!/usr/bin/env python3
"""Draw the explanatory diagrams of some notebooks and embed them in the text.

Every diagram is one function in this file. The picture goes into a markdown cell as base64
(``![alt](data:image/png;base64,…)``): this form is shown by Jupyter, GitHub and Google Colab,
and the notebook needs no extra file.

    python scripts/draw_diagrams.py                     # draw all diagrams, update the notebooks
    python scripts/draw_diagrams.py join                # only the diagrams whose name contains "join"
    python scripts/draw_diagrams.py --preview DIR       # write PNG files to DIR, change no notebook

To add a diagram:
1. Write ``![alt text]()`` in a markdown cell, on a line of its own, where the picture belongs.
2. Write a function here with ``@diagram(name, notebook, alt)``. The alt text must be the same in both
   places, because the script uses it to find the cell. It should say what the picture shows.
3. Run the script and look at the notebook.

Diagrams that are not listed here (for example the RAG pipelines) were drawn elsewhere.
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DPI = 110                       # 10 inches wide = 1100 pixels

INK, SOFT, LINE = "#1f2937", "#5f6b7a", "#d5dae1"
BLUE, ORANGE, GREEN, RED, PURPLE, GREY = "#1f6fc9", "#c9500f", "#0a7d66", "#b3261e", "#6b3fa0", "#6b7280"
TINT = {BLUE: "#e4effb", ORANGE: "#fdeadf", GREEN: "#def3ee", RED: "#fae4e2", PURPLE: "#eee6f7", GREY: "#f0f1f3"}

DIAGRAMS: dict[str, tuple[str, str, object]] = {}


def diagram(name: str, notebook: str, alt: str):
    """Register a drawing function under a name, with its notebook and its alt text."""
    def register(function):
        DIAGRAMS[name] = (notebook, alt, function)
        return function
    return register


# --- building blocks ----------------------------------------------------------------------
# All coordinates are inches. (0, 0) is the lower left corner.

def canvas(width: float, height: float):
    """An empty white picture without axes."""
    fig = plt.figure(figsize=(width, height), dpi=DPI, facecolor="white")
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.axis("off")
    return fig, ax


def text(ax, x, y, words, color=INK, size=12, bold=False, ha="center", va="center", mono=False):
    ax.text(x, y, words, color=color, fontsize=size, fontweight="bold" if bold else "normal", ha=ha, va=va,
            family="DejaVu Sans Mono" if mono else "DejaVu Sans", linespacing=1.35)


def box(ax, x, y, width, height, words="", color=BLUE, size=12, bold=True, mono=False, fill=None):
    """A rounded box with its lower left corner at (x, y)."""
    ax.add_patch(FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0,rounding_size=0.08",
                                facecolor=fill or TINT.get(color, "white"), edgecolor=color, linewidth=1.8))
    text(ax, x + width / 2, y + height / 2, words, size=size, bold=bold, mono=mono)


def arrow(ax, start, end, color=INK, width=1.8, curve=0.0):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=15, color=color, linewidth=width,
                                 shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={curve}"))


def table(ax, x, top, header, rows, widths, marks=None, row_height=0.36, size=11, head_color=INK, mono=False):
    """A table with its upper left corner at (x, top). marks = {(row, column): color} highlights cells."""
    marks = marks or {}
    for r, row in enumerate([header, *rows]):
        left, y = x, top - (r + 1) * row_height
        for c, (cell, width) in enumerate(zip(row, widths)):
            color = marks.get((r - 1, c))
            ax.add_patch(Rectangle((left, y), width, row_height, linewidth=1.0, edgecolor="white" if r == 0 else LINE,
                                   facecolor=head_color if r == 0 else TINT[color] if color else "white"))
            text(ax, left + width / 2, y + row_height / 2 - 0.01, cell, size=size, mono=mono and r > 0,
                 color="white" if r == 0 else color or INK, bold=r == 0 or bool(color))
            left += width
    for (r, c), color in marks.items():                          # frames last, so that no neighbour covers them
        ax.add_patch(Rectangle((x + sum(widths[:c]), top - (r + 2) * row_height), widths[c], row_height,
                               facecolor="none", edgecolor=color, linewidth=1.8))


def note(ax, x, y, words, color, line=0.3):
    """A short line and a remark to the right of a table row."""
    ax.plot([x, x + line], [y, y], color=color, linewidth=1.8)
    text(ax, x + line + 0.1, y, words, color=color, size=11, bold=True, ha="left")


# --- Module 2, Appendix A6: data cleaning -------------------------------------------------
A6 = "02_data_science/A6_data_cleaning.ipynb"


@diagram("cleaning-problems", A6,
         "Nine rows of the ticket file with the problems marked: four spellings of one channel, a dot for thousands, "
         "a long but real waiting time, two versions of one ticket, a row that appears twice, a small letter in a "
         "customer number, a dash instead of a rating, the code 9999 and the impossible value -12")
def cleaning_problems():
    fig, ax = canvas(10.6, 4.35)
    rows = [("T-1002", "06.10. 15:27", '"Email "', "C-006", "1.451", ""),
            ("T-1006", "08.10. 17:23", '"EMAIL"', "C-008", "5.760", ""),
            ("T-1013", "10.10. 16:54", '"email"', "C-029", "605", "1"),
            ("T-1013", "07.10. 16:54", '"email"', "C-029", "605", ""),
            ("T-1032", "19.10. 10:52", '"E-Mail"', "C-039", "1.066", ""),
            ("T-1032", "19.10. 10:52", '"E-Mail"', "C-039", "1.066", ""),
            ("T-1089", "08.10. 10:18", '"chat"', "c-006", "2", "-"),
            ("T-1150", "07.10. 17:47", '"Telephone"', "C-035", "9999", ""),
            ("T-1159", "15.10. 14:57", '"phone"', "C-013", "-12", "3")]
    marks = {(0, 2): PURPLE, (1, 2): PURPLE, (2, 2): PURPLE, (4, 2): PURPLE, (0, 4): BLUE, (1, 4): GREEN,
             (2, 0): ORANGE, (3, 0): ORANGE, (2, 1): ORANGE, (3, 1): ORANGE, (4, 0): ORANGE, (5, 0): ORANGE,
             (6, 3): GREY, (6, 5): GREY, (7, 4): RED, (8, 4): RED}
    top, height, right = 4.2, 0.37, 6.6
    table(ax, 0.15, top, ("ticket_id", "updated", "channel", "customer", "wait_min", "rating"), rows,
          (0.95, 1.35, 1.35, 1.05, 1.0, 0.75), marks, row_height=height)
    for row, words, color in [(0, "§5  a dot for thousands", BLUE), (1, "§7  very long, but real", GREEN),
                              (2.5, "§8  two versions of one ticket", ORANGE), (4.5, "§8  the same row twice", ORANGE),
                              (6, "§5  a gap, written as a dash", GREY), (7, "§7  a code: nobody answered", RED),
                              (8, "§7  impossible", RED)]:
        note(ax, right, top - (row + 1.5) * height, words, color)
    for first in (2, 4):                                         # brackets around the two pairs of rows
        y = top - (first + 1) * height
        ax.plot([right + 0.08] * 2, [y - 0.05, y - 2 * height + 0.05], color=ORANGE, linewidth=1.8)
    text(ax, 3.1, 0.22, "§4  one channel, four spellings", color=PURPLE, size=11, bold=True)
    text(ax, 5.05, 0.22, "§10  a small c", color=GREY, size=11, bold=True, ha="left")
    return fig


@diagram("missing-values", A6,
         "A small table with two missing ratings and four ways to handle them: leave the gaps, drop the rows, "
         "fill the gaps with the median, or fill them and mark them in an extra column")
def missing_values():
    fig, ax = canvas(10.6, 3.35)
    waits, ratings = ("2 min", "26 h", "4 min", "31 h", "9 h"), ("5", "", "4", "", "3")
    gaps, top, width = [i for i, r in enumerate(ratings) if not r], 2.75, (0.8, 0.8)

    def panel(x, title, words, color, rows, widths, marks, header=("wait", "rating")):
        text(ax, x + sum(widths) / 2, top + 0.27, title, color=color, size=13, bold=True)
        table(ax, x, top, header, rows, widths, marks, row_height=0.35, head_color=color)
        text(ax, x + sum(widths) / 2, 0.27, words, color=color, size=10.5)

    rows = list(zip(waits, ratings))
    panel(0.2, "leave the gaps", "Averages skip them.\nReport the count.", INK, rows, width, {(i, 1): ORANGE for i in gaps})
    panel(2.75, "drop the rows", "Two customers are gone.\nThey had waited longest.", RED,
          [r for r in rows if r[1]], width, {})
    filled = [(w, r or "4") for w, r in rows]
    panel(5.25, "fill the gaps", "Two ratings\nare invented.", BLUE, filled, width, {(i, 1): BLUE for i in gaps})
    panel(7.7, "fill and flag", "Invented too,\nbut you can see it.", GREEN, [(*r, "yes" if i in gaps else "no") for i, r in enumerate(filled)],
          (0.8, 0.8, 1.05), {(i, c): GREEN for i in gaps for c in (1, 2)}, ("wait", "rating", "missing"))
    return fig


@diagram("join-surprises", A6,
         "A join of tickets with contracts. Customer C-012 has two contracts, so ticket T-2 appears twice in the result. "
         "Customer C-099 has no contract, so ticket T-3 has a gap in the column plan")
def join_surprises():
    fig, ax = canvas(10.6, 3.0)
    top, height = 2.45, 0.37

    def row_y(row):
        return top - (row + 1.5) * height

    text(ax, 1.0, top + 0.25, "tickets", size=13, bold=True)
    table(ax, 0.15, top, ("ticket", "customer"), [("T-1", "C-001"), ("T-2", "C-012"), ("T-3", "C-099")], (0.75, 1.0),
          {(0, 1): BLUE, (1, 1): ORANGE, (2, 1): GREY}, row_height=height)
    text(ax, 4.5, top + 0.25, "contracts", size=13, bold=True)
    table(ax, 3.35, top, ("customer", "plan"), [("C-001", "Business"), ("C-012", "Team"), ("C-012", "Business")], (1.0, 1.2),
          {(0, 0): BLUE, (1, 0): ORANGE, (2, 0): ORANGE}, row_height=height)
    text(ax, 8.55, top + 0.25, 'tickets.merge(contracts, how="left")', size=11, bold=True, mono=True)
    table(ax, 7.1, top, ("ticket", "customer", "plan"),
          [("T-1", "C-001", "Business"), ("T-2", "C-012", "Team"), ("T-2", "C-012", "Business"), ("T-3", "C-099", "NaN")],
          (0.75, 1.0, 1.15), {(1, 0): ORANGE, (2, 0): ORANGE, (3, 2): GREY}, row_height=height)
    arrow(ax, (1.95, row_y(0)), (3.3, row_y(0)), BLUE)
    arrow(ax, (1.95, row_y(1)), (3.3, row_y(1)), ORANGE)
    arrow(ax, (1.95, row_y(1) - 0.05), (3.3, row_y(2)), ORANGE)
    text(ax, 1.4, row_y(2) - height, "no partner", color=GREY, size=11, bold=True)
    arrow(ax, (5.75, row_y(1)), (6.9, row_y(1)), INK, width=2.2)
    text(ax, 1.0, 0.35, "3 rows", size=12, bold=True)
    text(ax, 4.5, 0.35, "C-012 is in the list twice", color=ORANGE, size=12, bold=True)
    text(ax, 8.55, 0.35, "4 rows: T-2 is counted twice", color=ORANGE, size=12, bold=True)
    return fig


# --- Module 2, Appendix A7: exploratory data analysis -------------------------------------
A7 = "02_data_science/A7_exploratory_data_analysis.ipynb"


@diagram("eda-steps", A7,
         "Seven steps in a row. About the table: 1 source, what is one row; 2 structure, which kind of column; "
         "3 sense, can these values be true. About the world behind it: 4 one column, what is normal; 5 two columns, "
         "what goes together; 6 groups, is it the same everywhere. For the reader: 7 write it down. "
         "An arrow leads back from the later steps to step 3: a surprise sends you back")
def eda_steps():
    fig, ax = canvas(10.6, 3.5)
    steps = [("1", "Source", "What is\none row?", BLUE), ("2", "Structure", "Which kind\nof column?", BLUE),
             ("3", "Sense", "Can these\nvalues be true?", BLUE), ("4", "One column", "What is normal,\nwhat is extreme?", ORANGE),
             ("5", "Two columns", "What goes\ntogether?", ORANGE), ("6", "Groups", "Is it the same\neverywhere?", ORANGE),
             ("7", "Write it down", "Found, to check,\nnot knowable", GREEN)]
    width, gap, low, height = 1.36, 0.125, 1.0, 1.6
    middles = [0.15 + i * (width + gap) + width / 2 for i in range(len(steps))]
    for (number, name, question, color), x in zip(steps, middles):
        box(ax, x - width / 2, low, width, height, color=color)
        text(ax, x, low + height - 0.28, number, color=color, size=17, bold=True)
        text(ax, x, low + height - 0.66, name, color=color, size=11.5, bold=True)
        text(ax, x, low + 0.4, question, size=10.5)
    for first, last, words, color in [(0, 2, "about the table", BLUE), (3, 5, "about the world behind it", ORANGE),
                                      (6, 6, "for the reader", GREEN)]:
        left, right = middles[first] - width / 2, middles[last] + width / 2
        ax.plot([left, right], [2.8, 2.8], color=color, linewidth=2.5, solid_capstyle="butt")
        text(ax, (left + right) / 2, 3.07, words, color=color, size=12.5, bold=True)
    ax.plot([middles[5], middles[5], middles[2]], [low, 0.62, 0.62], color=INK, linewidth=1.8)
    arrow(ax, (middles[2], 0.62), (middles[2], low - 0.02))
    text(ax, (middles[2] + middles[5]) / 2, 0.36, "A surprise? Go back and check the values first.", size=11.5, bold=True)
    return fig


# --- drawing and embedding ----------------------------------------------------------------

def draw(name: str) -> bytes:
    """Draw one diagram and return it as a small PNG file."""
    fig = DIAGRAMS[name][2]()
    buffer = io.BytesIO()
    fig.savefig(buffer, dpi=DPI, facecolor="white")
    plt.close(fig)
    picture = Image.open(buffer).convert("RGB").quantize(colors=64, method=Image.Quantize.MEDIANCUT)
    small = io.BytesIO()
    picture.save(small, format="PNG", optimize=True)
    return small.getvalue()


def embed(name: str, png: bytes) -> bool:
    """Put the picture into its notebook. Return True if the file changed."""
    notebook, alt, _ = DIAGRAMS[name]
    path = ROOT / notebook
    nb = json.loads(path.read_text(encoding="utf-8"))
    place = re.compile(r"!\[" + re.escape(alt) + r"\]\([^)\s]*\)")
    cells = [c for c in nb["cells"] if c["cell_type"] == "markdown" and place.search("".join(c["source"]))]
    if len(cells) != 1:
        raise SystemExit(f"{name}: found {len(cells)} cells in {notebook} with the line ![{alt[:40]}…]()")
    picture = f"![{alt}](data:image/png;base64,{base64.b64encode(png).decode()})"       # one line: Colab needs that
    old = "".join(cells[0]["source"])
    new = place.sub(lambda _: picture, old)
    if new == old:
        return False
    cells[0]["source"] = new.splitlines(keepends=True)
    path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("names", nargs="*", help="only diagrams whose name contains one of these words")
    parser.add_argument("--preview", metavar="DIR", help="write PNG files to this folder and change no notebook")
    args = parser.parse_args()

    chosen = [n for n in DIAGRAMS if not args.names or any(word in n for word in args.names)]
    if not chosen:
        print(f"No diagram matches {args.names}. Known: {', '.join(DIAGRAMS)}")
        return 1
    for name in chosen:
        png = draw(name)
        if args.preview:
            target = Path(args.preview) / f"{name}.png"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(png)
            state = f"saved as {target}"
        else:
            state = f"{'updated' if embed(name, png) else 'unchanged'} in {DIAGRAMS[name][0]}"
        print(f"{name:24} {len(png) / 1024:5.0f} KB  {state}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
