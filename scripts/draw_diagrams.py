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
2. Write a function here with ``@diagram(name, notebook, alt)``, or with several notebooks in a tuple. The
   alt text must be the same in both places, because the script uses it to find the cell. It should say what the picture shows.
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
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DPI = 110                       # 10 inches wide = 1100 pixels

INK, SOFT, LINE = "#1f2937", "#5f6b7a", "#d5dae1"
BLUE, ORANGE, GREEN, RED, PURPLE, GREY = "#1f6fc9", "#c9500f", "#0a7d66", "#b3261e", "#6b3fa0", "#6b7280"
TINT = {BLUE: "#e4effb", ORANGE: "#fdeadf", GREEN: "#def3ee", RED: "#fae4e2", PURPLE: "#eee6f7", GREY: "#f0f1f3"}

DIAGRAMS: dict[str, tuple[tuple[str, ...], str, object]] = {}


def diagram(name: str, notebooks: str | tuple[str, ...], alt: str):
    """Register a drawing function under a name, with its notebook (or several) and its alt text."""
    def register(function):
        DIAGRAMS[name] = ((notebooks,) if isinstance(notebooks, str) else notebooks, alt, function)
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


def box(ax, x, y, width, height, words="", color=BLUE, size=12, bold=True, mono=False, fill=None, dashed=False):
    """A rounded box with its lower left corner at (x, y)."""
    ax.add_patch(FancyBboxPatch((x, y), width, height, boxstyle="round,pad=0,rounding_size=0.08",
                                facecolor=fill or TINT.get(color, "white"), edgecolor=color, linewidth=1.8,
                                linestyle=(0, (4, 2.5)) if dashed else "-"))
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


# --- Module 1, Notebook 2: loops ----------------------------------------------------------
NB2, FAST2 = "01_foundations/02_control_structures.ipynb", "fast_track/02_control_structures.ipynb"


@diagram("for-while", (NB2, FAST2),
         "Two flow charts. for: is a ticket left? If yes, route this ticket and ask again; if no, go on below the loop. "
         "while: are attempts left and no success yet? If yes, count the attempt, call the model and ask again; "
         "if no, go on below the loop")
def for_while():
    fig, ax = canvas(10.6, 4.1)
    ax.plot([5.3, 5.3], [0.2, 3.9], color=LINE, linewidth=1.5)
    for x, keyword, question, action, remark, color in [
            (2.35, "for", "a ticket\nleft?", "route this ticket", "one round for each ticket", BLUE),
            (7.75, "while", "attempts left and\nno success yet?", "attempt += 1\ncall the model",
             "as many rounds as needed, here 1 to 5", ORANGE)]:
        text(ax, x, 3.82, keyword, color=color, size=17, bold=True, mono=True)
        ax.add_patch(Polygon([(x - 1.25, 2.75), (x, 3.5), (x + 1.25, 2.75), (x, 2.0)], closed=True,
                             facecolor=TINT[color], edgecolor=color, linewidth=1.8))
        text(ax, x, 2.75, question, size=11, bold=True)
        arrow(ax, (x, 2.0), (x, 1.55))
        text(ax, x + 0.3, 1.8, "yes", size=11)
        box(ax, x - 1.15, 0.85, 2.3, 0.7, action, color=color, size=11)
        ax.plot([x - 1.15, x - 1.75, x - 1.75], [1.2, 1.2, 2.75], color=INK, linewidth=1.8)
        arrow(ax, (x - 1.75, 2.75), (x - 1.25, 2.75))
        arrow(ax, (x + 1.25, 2.75), (x + 1.75, 2.75), GREY)
        text(ax, x + 1.5, 2.95, "no", color=SOFT, size=11)
        text(ax, x + 1.8, 2.75, "go on\nbelow", color=SOFT, size=11, ha="left")
        text(ax, x, 0.42, remark, color=SOFT, size=11)
    return fig


@diagram("break-continue", (NB2, FAST2),
         "break: the loop reads the scores 0.97, 0.94, 0.91 and 0.42, stops at 0.42 because it is below 0.5, and never "
         "reads 0.88. continue: the loop reads all seven durations, but does not use -1.0, 0.0 and -3.0")
def break_continue():
    fig, ax = canvas(10.6, 3.6)
    width, height, left = 0.95, 0.55, 2.75

    def row(y, keyword, words, values, skipped, stop, color):
        text(ax, 0.2, y + 0.42, keyword, color=color, size=16, bold=True, ha="left", mono=True)
        text(ax, 0.2, y - 0.02, words, color=SOFT, size=11, ha="left")
        for i, value in enumerate(values):
            x = left + i * (width + 0.12)
            look = RED if i == stop else ORANGE if i in skipped else GREY if stop is not None and i > stop else BLUE
            box(ax, x, y, width, height, value, color=look, mono=True, bold=look != GREY, dashed=look in (ORANGE, GREY))
            if i > 0 and (stop is None or i <= stop):
                arrow(ax, (x - 0.12 - width / 2, y + height + 0.03), (x + width / 2 - 0.05, y + height + 0.03), INK, 1.4, curve=-0.45)

    row(2.35, "break", "stop at the first\nlow score", ("0.97", "0.94", "0.91", "0.42", "0.88"), (), 3, RED)
    step = width + 0.12
    text(ax, left + 3 * step + width / 2, 2.12, "below 0.5: found, so stop", color=RED, size=11, bold=True)
    text(ax, left + 5 * step, 2.35 + height / 2, "never read", color=SOFT, size=11, bold=True, ha="left")
    row(0.65, "continue", "leave out the\nbad records", ("4.2", "-1.0", "7.1", "0.0", "5.8", "-3.0", "6.5"), (1, 3, 5), None, ORANGE)
    text(ax, left + 3 * step + width / 2, 0.4, "zero or negative: read, but not used", color=ORANGE, size=11, bold=True)
    return fig


# --- Module 1, Notebook 3: slices ---------------------------------------------------------
NB3, FAST3 = "01_foundations/03_lists_data_structures.ipynb", "fast_track/03_lists_and_dicts.ipynb"


@diagram("slice-cuts", (NB3, FAST3),
         "The ten latencies as boxes. The cuts between them have the numbers 0 to 10 from the front and -10 to -1 from the "
         "end. The slice from 0 to 3 takes the first three boxes, the slice from -3 to the end takes the last three")
def slice_cuts():
    fig, ax = canvas(10.6, 3.15)
    values = (180, 195, 210, 178, 232, 169, 204, 199, 217, 188)
    left, width, low, height = 1.55, 0.88, 1.25, 0.62
    for i, value in enumerate(values):
        color = ORANGE if i < 3 else GREEN if i > 6 else GREY
        box(ax, left + i * width + 0.05, low, width - 0.1, height, str(value), color=color, mono=True, bold=color != GREY)
    for i in range(len(values) + 1):
        x = left + i * width
        ax.plot([x, x], [low - 0.1, low + height + 0.1], color=INK, linewidth=1.3, linestyle=(0, (3, 2)))
        text(ax, x, low + height + 0.26, str(i), size=12, bold=i in (0, 3), color=ORANGE if i in (0, 3) else INK)
        if i < len(values):
            text(ax, x, low - 0.26, str(i - len(values)), size=12, bold=i == 7, color=GREEN if i == 7 else SOFT)
    text(ax, 0.1, low + height + 0.26, "from the front", color=SOFT, size=10.5, ha="left")
    text(ax, 0.1, low - 0.26, "from the end", color=SOFT, size=10.5, ha="left")
    for start, end, y, words, color in [(0, 3, 2.5, "latency_ms[0:3]", ORANGE), (7, 10, 0.62, "latency_ms[-3:]", GREEN)]:
        ax.add_patch(FancyArrowPatch((left + start * width, y), (left + end * width, y), arrowstyle="<|-|>", mutation_scale=13,
                                     color=color, linewidth=1.8, shrinkA=0, shrinkB=0))
        text(ax, left + (start + end) / 2 * width, y + (0.28 if y > 1 else -0.28), words, color=color, size=13, bold=True, mono=True)
    return fig


# --- Module 1, Notebook 4: nested dictionaries --------------------------------------------
NB4 = "01_foundations/04_dictionaries_advanced.ipynb"


@diagram("nested-path", NB4,
         "The way to the reply text in four steps: from the dictionary api_response to the key choices, whose value is a "
         "list; to its first element 0, a dictionary; to the key message, whose value is a dictionary; to the key content, "
         "whose value is the text: Refunds take 5 business days")
def nested_path():
    fig, ax = canvas(10.6, 3.8)
    middle, height, gap = 2.12, 0.42, 0.14
    columns = [(0.1, 1.5, ("api_response",), 0, "dict", BLUE), (2.05, 1.35, ('"request_id"', '"model"', '"choices"', '"usage"'), 2, "list", ORANGE),
               (3.85, 0.6, ("0",), 0, "dict", BLUE), (4.9, 1.65, ('"index"', '"message"', '"finish_reason"'), 1, "dict", BLUE),
               (7.0, 1.15, ('"role"', '"content"'), 1, "str", GREEN)]
    previous = None
    for x, width, names, chosen, kind, color in columns:
        for i, name in enumerate(names):
            y = middle + (chosen - i) * (height + gap)
            main = i == chosen
            box(ax, x, y, width, height, name, color=color if main else GREY, mono=True, size=10.5, bold=main)
            if previous is not None:
                arrow(ax, (previous, middle + height / 2), (x - 0.03, y + height / 2), INK if main else "#b9c0ca", 2.0 if main else 1.2)
        text(ax, x + width / 2, 0.98, kind, color=color, size=12, bold=True)
        previous = x + width
    text(ax, 0.1, 1.28, "The type after each step:", color=SOFT, size=10.5, ha="left")
    arrow(ax, (previous, middle + height / 2), (8.52, middle + height / 2), INK, 2.0)
    box(ax, 8.55, middle - 0.14, 1.95, 0.7, "Refunds take\n5 business days.", color=GREEN, size=11)
    pieces = [("api_response", BLUE), ('["choices"]', BLUE), ("[0]", ORANGE), ('["message"]', BLUE), ('["content"]', BLUE)]
    size, x = 13, 2.65
    for words, color in pieces:                                  # one character is 0.6 * size / 72 inches wide
        text(ax, x, 0.35, words, color=color, size=size, bold=True, ha="left", mono=True)
        x += len(words) * 0.602 * size / 72
    return fig


# --- Module 1, Notebook 5: print and return -----------------------------------------------
NB5, FAST4 = "01_foundations/05_functions_modules.ipynb", "fast_track/04_functions.ipynb"


@diagram("print-return", (NB5, FAST4),
         "a = show_words(message): print writes 4 on the screen, Python hands back None, so a is None and a * 100 is an error. "
         "b = count_words(message): return hands the 4 back, b is 4 and b * 100 works")
def print_return():
    fig, ax = canvas(10.6, 3.2)
    for y, call, color, value, remark in [(1.95, "a = show_words(message)", RED, "a is None", "a * 100 is an error"),
                                          (0.55, "b = count_words(message)", GREEN, "b is 4", "b * 100 works")]:
        box(ax, 0.2, y, 3.05, 0.7, call, color=GREY, mono=True, size=12)
        box(ax, 8.1, y, 2.2, 0.7, value, color=color, mono=True, size=12)
        text(ax, 9.2, y - 0.22, remark, color=color, size=11, bold=True)
    arrow(ax, (3.3, 2.45), (4.55, 2.72), RED, 2.2)
    text(ax, 3.75, 2.87, "print", color=RED, size=13, bold=True, mono=True)
    box(ax, 4.6, 2.42, 2.35, 0.62, "4", color=INK, mono=True, size=12, fill="#f7f8fa")
    text(ax, 7.05, 2.87, "the screen", color=SOFT, size=11, ha="left")
    ax.plot([3.3, 7.9], [2.15, 2.15], color=GREY, linewidth=1.6, linestyle=(0, (4, 3)))
    arrow(ax, (7.85, 2.15), (8.05, 2.15), GREY, 1.6)
    text(ax, 5.6, 1.95, "no return: Python hands back None", color=SOFT, size=11)
    arrow(ax, (3.3, 0.9), (8.05, 0.9), GREEN, 2.2)
    text(ax, 5.65, 1.12, "return", color=GREEN, size=13, bold=True, mono=True)
    text(ax, 5.65, 0.68, "the 4 comes back to the line of the call", color=SOFT, size=11)
    return fig


# --- Module 2, Notebook 7: rows and groups ------------------------------------------------
NB7, FAST6 = "02_data_science/07_pandas_fundamentals.ipynb", "fast_track/06_pandas_fundamentals.ipynb"


@diagram("loc-iloc", NB7,
         "A table with three rows. Their labels are c, a and b, their positions 0, 1 and 2. iloc with 0 counts from the top "
         "and finds the first row, Cara. loc with a looks for the label and finds the second row, Ana")
def loc_iloc():
    fig, ax = canvas(10.6, 2.4)
    top, height, left = 2.2, 0.42, 4.15
    table(ax, left, top, ("index", "name", "age"), [("c", "Cara", "41"), ("a", "Ana", "29"), ("b", "Ben", "35")], (0.85, 1.1, 0.8),
          {(r, c): color for r, color in ((0, ORANGE), (1, BLUE)) for c in range(3)}, row_height=height, size=12)

    def row_y(row):
        return top - (row + 1.5) * height

    text(ax, left - 0.4, top - height / 2, "position", color=SOFT, size=11)
    for row in range(3):
        text(ax, left - 0.4, row_y(row), str(row), size=13, bold=row == 0, color=ORANGE if row == 0 else SOFT)
    box(ax, 0.3, row_y(0) - 0.25, 1.75, 0.5, ".iloc[0]", color=ORANGE, size=14, mono=True)
    arrow(ax, (2.1, row_y(0)), (left - 0.62, row_y(0)), ORANGE, 2.2)
    text(ax, 1.17, row_y(1) - 0.38, "counts from the top:\nthe row in position 0,\nwhatever its label is", color=SOFT, size=11)
    right = left + 2.75
    box(ax, 8.4, row_y(1) - 0.25, 1.75, 0.5, '.loc["a"]', color=BLUE, size=14, mono=True)
    arrow(ax, (8.35, row_y(1)), (right + 0.06, row_y(1)), BLUE, 2.2)
    text(ax, 9.27, row_y(2) - 0.17, 'looks for the label "a",\nwherever that row is', color=SOFT, size=11)
    return fig


@diagram("groupby", (NB7, FAST6),
         "Split, apply, combine with the eight calls. Split: the table is divided into the three calls of claude-haiku and the "
         "five calls of gpt-4o-mini. Apply: the mean of cost_usd is 0.001281 and 0.000684. Combine: one table with one row "
         "for each model")
def groupby():
    fig, ax = canvas(10.6, 4.3)
    calls = [("001", "gpt-4o-mini", "0.000580"), ("002", "gpt-4o-mini", "0.000746"), ("003", "claude-haiku", "0.000984"),
             ("004", "gpt-4o-mini", "0.001200"), ("005", "claude-haiku", "0.001344"), ("006", "gpt-4o-mini", "0.000541"),
             ("007", "claude-haiku", "0.001516"), ("008", "gpt-4o-mini", "0.000353")]
    top, height = 3.62, 0.36
    color_of = {"claude-haiku": ORANGE, "gpt-4o-mini": BLUE}
    text(ax, 1.5, 4.0, "df", size=13, bold=True, mono=True)
    for left, number, words in [(4.05, "1", "split by model"), (6.45, "2", "apply mean()"), (8.75, "3", "combine")]:
        ax.add_patch(Circle((left, 4.0), 0.15, facecolor=INK, edgecolor="none"))
        text(ax, left, 3.99, number, color="white", size=11, bold=True)
        text(ax, left + 0.25, 4.0, words, size=13, bold=True, ha="left")
    marks = {(r, c): color_of[row[1]] for r, row in enumerate(calls) for c in (1, 2)}
    table(ax, 0.1, top, ("req.", "model", "cost_usd"), calls, (0.55, 1.3, 0.95), marks, row_height=height, size=10.5)
    out = 2.95
    for model, first, mean, result_row in [("claude-haiku", 3.62, "0.001281", 0), ("gpt-4o-mini", 1.98, "0.000684", 1)]:
        color, rows = color_of[model], [(r[1], r[2]) for r in calls if r[1] == model]
        table(ax, 3.85, first, ("model", "cost_usd"), rows, (1.3, 0.95), {(r, 1): color for r in range(len(rows))}, row_height=height * 0.87, size=10.5, head_color=color)
        y = first - (len(rows) + 1) * height * 0.87 / 2
        arrow(ax, (out, y * 0.5 + 1.0), (3.78, y), color, 2.2)
        box(ax, 6.65, y - 0.25, 1.15, 0.5, mean, color=color, size=12)
        arrow(ax, (6.17, y), (6.6, y), color, 2.2)
        arrow(ax, (7.85, y), (8.3, 2.6 - (result_row + 1.5) * height), color, 2.2)
    table(ax, 8.35, 2.6, ("model", "cost_usd"), [("claude-haiku", "0.001281"), ("gpt-4o-mini", "0.000684")], (1.25, 0.9),
          {(0, 1): ORANGE, (1, 1): BLUE}, row_height=height, size=10.5)
    return fig


# --- Module 2, Notebook 8: axes -----------------------------------------------------------
NB8 = "02_data_science/08_numpy_fundamentals.ipynb"


@diagram("axis", NB8,
         "The matrix with three models as rows and four latency statistics as columns. axis=0 runs down the rows and gives one "
         "mean for each column: 1920, 1823, 3033 and 3823. axis=1 runs along the columns and gives one mean for each row: "
         "2582.5, 3202.5 and 2165")
def axis():
    fig, ax = canvas(10.6, 3.05)
    top, height, left, widths = 2.95, 0.42, 1.0, (1.45, 1.0, 1.0, 1.0, 1.0)
    rows = [("gpt-4o-mini", "1820", "1740", "2950", "3820"), ("claude-haiku", "2410", "2280", "3640", "4480"),
            ("internal-llm", "1530", "1450", "2510", "3170")]
    table(ax, left, top, ("", "mean", "p50", "p95", "p99"), rows, widths, row_height=height, size=12)
    right, bottom = left + sum(widths), top - 4 * height
    for r, value in enumerate(("2582.5", "3202.5", "2165.0")):
        y = top - (r + 1.5) * height
        arrow(ax, (right + 0.08, y), (right + 0.62, y), ORANGE, 2.2)
        box(ax, right + 0.68, y - 0.17, 0.95, 0.34, value, color=ORANGE)
    for c, value in enumerate(("1920.0", "1823.3", "3033.3", "3823.3")):
        x = left + widths[0] + c + 0.5
        arrow(ax, (x, bottom - 0.08), (x, bottom - 0.55), BLUE, 2.2)
        box(ax, x - 0.44, bottom - 0.98, 0.88, 0.37, value, color=BLUE)
    text(ax, right + 1.75, top - 2 * height, "mean(axis=1)", color=ORANGE, size=14, bold=True, ha="left", mono=True)
    text(ax, right + 1.75, top - 2.95 * height, "along each row:\none value per model", color=SOFT, size=11, ha="left")
    text(ax, left + widths[0] - 0.12, bottom - 0.62, "mean(axis=0)", color=BLUE, size=14, bold=True, ha="right", mono=True)
    text(ax, left + widths[0] - 0.12, bottom - 1.02, "down each column:\none value per statistic", color=SOFT, size=11, ha="right")
    return fig


# --- Module 2, Notebook 9: charts ---------------------------------------------------------
NB9, FAST7 = "02_data_science/09_matplotlib_basics.ipynb", "fast_track/07_visualization_and_stats.ipynb"


@diagram("box-plot", (NB9, FAST7),
         "Thirteen waiting times as dots and the box plot of the same values. The box goes from 5 (Q1) to 9 (Q3), the line in "
         "the box is the median 7. The whiskers end at 2 and at 11, the last values that are not more than 6 away from the "
         "box. The value 19 is further away and is drawn as an outlier")
def box_plot():
    values = [2, 3, 4, 5, 5, 6, 7, 8, 8, 9, 10, 11, 19]           # Q1 = 5, median = 7, Q3 = 9, 1.5 * IQR = 6
    fig, ax = canvas(10.6, 3.95)
    left, scale, low, height = 0.8, 0.45, 1.75, 0.62

    def at(value):
        return left + value * scale

    middle = low + height / 2
    ax.plot([at(2), at(5)], [middle] * 2, color=INK, linewidth=1.8)
    ax.plot([at(9), at(11)], [middle] * 2, color=INK, linewidth=1.8)
    for end in (2, 11):
        ax.plot([at(end)] * 2, [middle - 0.16, middle + 0.16], color=INK, linewidth=1.8)
    ax.add_patch(Rectangle((at(5), low), at(9) - at(5), height, facecolor=TINT[BLUE], edgecolor=BLUE, linewidth=2))
    ax.plot([at(7)] * 2, [low, low + height], color=ORANGE, linewidth=3.5, solid_capstyle="butt")
    ax.plot(at(19), middle, "o", color=RED, markersize=9)
    for value in sorted(set(values)):                            # the values themselves, equal ones on top of each other
        for k in range(values.count(value)):
            ax.plot(at(value), 0.87 + k * 0.2, "o", color=RED if value == 19 else GREY, markersize=8)
    ax.plot([at(0), at(20)], [0.7] * 2, color=INK, linewidth=1.2)
    for tick in range(0, 21, 5):
        ax.plot([at(tick)] * 2, [0.7, 0.64], color=INK, linewidth=1.2)
        text(ax, at(tick), 0.49, str(tick), color=SOFT, size=11)
    text(ax, at(10), 0.2, "waiting time in minutes", color=SOFT, size=11)
    for value, y, words, color in [(2, 2.77, "smallest value\nin reach: 2", INK), (5, 3.1, "Q1 = 5", BLUE), (7, 3.62, "median = 7\nthe value in the middle", ORANGE),
                                   (9, 3.1, "Q3 = 9", BLUE), (11, 2.77, "largest value\nin reach: 11", INK), (19, 2.77, "outlier: 19\nout of reach", RED)]:
        start = low + height if value in (5, 7, 9) else middle + 0.16
        ax.plot([at(value)] * 2, [start + 0.04, y - (0.14 if "\n" not in words else 0.25)], color=color, linewidth=1.0, linestyle=(0, (2, 2)))
        text(ax, at(value), y, words, color=color, size=11, bold=True)
    text(ax, at(12) + 0.05, middle - 0.02, "reach of the whiskers:\n1.5 × the length of the box = 6,\nso from 5 − 6 to 9 + 6", color=SOFT, size=10.5, ha="left")
    text(ax, at(7), low - 0.17, "the middle half of the values", color=BLUE, size=10.5)
    return fig


@diagram("chart-chooser", (NB9, FAST7),
         "Six questions and the chart for each. How does it change over time: line, Section 3. Which category is larger: sorted "
         "bars, Section 4. How are the values distributed: histogram, Section 5. Do two numbers go together: scatter plot, "
         "Section 6. How do groups differ: box plots, Section 7. Where in the table are the high values: heatmap, Section 8")
def chart_chooser():
    fig, ax = canvas(10.6, 5.9)
    rng = np.random.default_rng(4)
    panels = [("How does it change\nover time?", "line", "§3", '.plot()'), ("Which category\nis larger?", "sorted bars", "§4", '.sort_values().plot(kind="barh")'),
              ("How are the values\ndistributed?", "histogram", "§5", "sns.histplot"), ("Do two numbers\ngo together?", "scatter plot", "§6", "sns.scatterplot"),
              ("How do groups\ndiffer?", "box plots", "§7", "sns.boxplot"), ("Where are the high\nvalues in a table?", "heatmap", "§8", "sns.heatmap")]
    width, height, gap = 3.35, 2.75, 0.17
    color = BLUE
    for i, (question, name, section, tool) in enumerate(panels):
        x, y = 0.1 + (i % 3) * (width + gap), 0.12 + (1 - i // 3) * (height + gap)
        box(ax, x, y, width, height, color="#b9c0ca", fill="white")
        text(ax, x + width / 2, y + height - 0.36, question, color=color, size=12, bold=True)
        text(ax, x + width / 2, y + 0.5, f"{name} ({section})", size=11.5, bold=True)
        text(ax, x + width / 2, y + 0.21, tool, color=SOFT, size=10.5, mono=True)
        small = fig.add_axes(((x + 0.55) / 10.6, (y + 0.82) / 5.9, (width - 1.1) / 10.6, 1.12 / 5.9))
        small.set(xticks=[], yticks=[])
        small.spines[["top", "right"]].set_visible(False)
        if name == "line":
            small.plot([3, 4, 3.6, 5, 5.8, 5.5, 7], color=color, linewidth=2.5)
        elif name == "sorted bars":
            small.barh(range(4), [2, 3.2, 4.5, 7], color=color, height=0.62)
        elif name == "histogram":
            small.bar(range(9), [1, 3, 6, 9, 8, 5, 3, 1.5, 0.8], color=color, width=0.92)
        elif name == "scatter plot":
            across = rng.uniform(0, 1, 34)
            small.scatter(across, across + rng.normal(0, 0.16, 34), color=color, s=16)
        elif name == "box plots":
            for k, (low, high) in enumerate([(2, 4), (4.5, 6.5), (3, 7)]):
                small.plot([k, k], [low - 1.3, high + 1.3], color=INK, linewidth=1.3)
                small.add_patch(Rectangle((k - 0.24, low), 0.48, high - low, facecolor=TINT[color], edgecolor=color, linewidth=1.8, zorder=3))
                small.plot([k - 0.24, k + 0.24], [(low + high) / 2 + 0.2] * 2, color=color, linewidth=2.5, zorder=4)
            small.set_xlim(-0.6, 2.6)
        else:
            small.imshow([[1, 2, 5, 3], [2, 8, 6, 2], [1, 4, 3, 1]], cmap="Blues", aspect="auto", vmin=0, vmax=9)
            small.spines[["left", "bottom"]].set_visible(False)
    return fig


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


def embed(name: str, notebook: str, png: bytes) -> bool:
    """Put the picture into one notebook. Return True if the file changed."""
    alt = DIAGRAMS[name][1]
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
            states = [f"saved as {target}"]
        else:
            states = [f"{'updated' if embed(name, notebook, png) else 'unchanged'} in {notebook}" for notebook in DIAGRAMS[name][0]]
        for state in states:
            print(f"{name:24} {len(png) / 1024:5.0f} KB  {state}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
