#!/usr/bin/env python
"""Check that the headings of each notebook make a well-formed page of the documentation.

The documentation takes the title of each page, and its entries in the menus, from the headings
of the notebook. The rules are:

1. the first cell is text, and starts with the title of the page (``# Title``);
2. there is only one title: all the other headings start with ``##`` or more;
3. headings do not skip levels (for example, from ``##`` to ``####``);
4. each heading has an empty line before it, a space after the ``#``, and no space before.
   Otherwise, the documentation shows it as normal text.

Usage: ``python .github/check_headings.py`` from any folder.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# These notebooks are not in the documentation
EXCLUDED_FOLDERS = {"Debug", ".ipynb_checkpoints"}


def headings(source):
    """Find the headings in a text cell, ignoring the comments inside blocks of code.

    Returns a list of (level, line, problem), where ``problem`` is empty for good headings.
    """
    found = []
    in_code = False
    previous = ""
    for line in source.split("\n"):
        if re.match(r"\s*(```|~~~)", line):
            in_code = not in_code
        elif not in_code and (match := re.match(r"( {0,3})(#{1,6})([^#].*)", line)):
            indent, marks, text = match.groups()
            problem = ""
            if indent:
                problem = "there is a space before the #"
            elif not text.startswith(" "):
                problem = "there is no space after the #"
            elif previous.strip():
                problem = "there is no empty line before it"
            found.append((len(marks), line.strip(), problem))
        previous = line
    return found


def check_notebook(path):
    """Return the list of problems in the headings of a notebook."""
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    problems = []

    first = "".join(cells[0]["source"])
    if cells[0]["cell_type"] != "markdown" or not first.startswith("# "):
        problems.append("the first cell does not start with a title (# Title)")

    last_level = 0
    n_titles = 0
    for number, cell in enumerate(cells):
        if cell["cell_type"] != "markdown":
            continue
        for level, line, problem in headings("".join(cell["source"])):
            where = f"cell {number}, '{line}'"
            if problem:
                problems.append(f"{where}: {problem}")
            n_titles += level == 1
            if level == 1 and n_titles > 1:
                problems.append(f"{where}: there is more than one title")
            if last_level and level > last_level + 1:
                problems.append(f"{where}: jumps from level {last_level} to {level}")
            last_level = level
    return problems


def main():
    """Check all notebooks, print the problems and return the number of bad notebooks."""
    n_bad = 0
    notebooks = [
        path
        for path in sorted(ROOT.rglob("*.ipynb"))
        if not EXCLUDED_FOLDERS.intersection(path.relative_to(ROOT).parts)
    ]
    for path in notebooks:
        problems = check_notebook(path)
        if problems:
            n_bad += 1
            print(path.relative_to(ROOT))
            for problem in problems:
                print(f"    {problem}")
    print(f"{n_bad} of {len(notebooks)} notebooks have problems in their headings")
    return n_bad


if __name__ == "__main__":
    sys.exit(main() > 0)
