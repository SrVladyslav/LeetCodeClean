"""Fill the README tables from the solution files in this repo.

Nº counts the problems in the order they are listed, from 1 to n across all the
tables. Done and Solution follow the files that exist. Data Structure and
Approach are copied from the tags in each file's docstring; without a tag, the
cell is kept.
"""

import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
README = ROOT / "README.md"
FOLDERS = ("easy", "medium", "hard")

# A problem row: the third cell holds the LeetCode link.
PROBLEM = re.compile(r"^\|[^|]*\|[^|]*\|[^|]*leetcode\.com/problems/([a-z0-9-]+)")
# A "|" that separates cells, as opposed to an escaped one inside a cell.
SEPARATOR = re.compile(r"(?<!\\)\|")
# A docstring tag at the start of a line, such as "[APPROACH]:".
TAG = re.compile(r"^[ \t]*\[([A-Z ]+)\]:", re.MULTILINE)
DONE = "✅"


def find_solutions():
    """Map each LeetCode slug to the solution files written for it."""
    solutions = {}
    for folder in FOLDERS:
        for path in sorted((ROOT / folder).glob("*.py")):
            slug = path.stem.lower().replace("_", "-")
            solutions.setdefault(slug, []).append(path.relative_to(ROOT))
    return solutions


def read_notes(path):
    """Map each tag in the file's docstring to its text, as a single line."""
    try:
        source = (ROOT / path).read_text(encoding="utf-8-sig")
        docstring = ast.get_docstring(ast.parse(source)) or ""
    except (SyntaxError, UnicodeDecodeError) as error:
        print(f"Warning: could not read {path.as_posix()}: {error}")
        return {}

    # Splitting on TAG gives [text before, tag, value, tag, value, ...].
    parts = TAG.split(docstring)
    return {
        tag: " ".join(value.split()).replace("|", "\\|")
        for tag, value in zip(parts[1::2], parts[2::2])
    }


def join_notes(notes, tag, current):
    """Join the text each file gives for a tag, or keep the current cell."""
    return "; ".join(n[tag] for n in notes if n.get(tag)) or current


def update_row(line, slug, section, paths, number):
    """Return the table row, brought up to date with the solution files."""
    row = line.rstrip("\r\n")
    # An empty string, the six cells, and what follows the last "|".
    parts = SEPARATOR.split(row.rstrip())
    if len(parts) != 8 or parts[-1]:
        print(f"Warning: row for '{slug}' does not have 6 cells, skipped.")
        return line
    old = [cell.strip() for cell in parts[1:-1]]
    _, _, exercise, structure, approach, _ = old

    for path in paths:
        if section in FOLDERS and path.parts[0] != section:
            print(f"Warning: {path.as_posix()} is listed as {section}.")

    notes = [read_notes(path) for path in paths]
    new = [
        str(number),
        DONE if paths else "",
        exercise,
        join_notes(notes, "DATA STRUCTURE", structure),
        join_notes(notes, "APPROACH", approach),
        ", ".join(f"[{p.name}]({p.as_posix()})" for p in paths),
    ]
    if new == old:
        return line
    cells = "".join(f" {cell} |" if cell else " |" for cell in new)
    return f"|{cells}{line[len(row) :]}"


def main():
    solutions = find_solutions()
    with README.open(encoding="utf-8", newline="") as file:
        lines = file.read().splitlines(keepends=True)

    section = None
    listed = set()
    number = 0
    for index, line in enumerate(lines):
        problem = PROBLEM.match(line)
        if line.startswith("## "):
            section = line[3:].strip().lower()
        elif problem:
            slug = problem.group(1)
            listed.add(slug)
            number += 1
            paths = solutions.get(slug, [])
            lines[index] = update_row(line, slug, section, paths, number)

    for slug, paths in solutions.items():
        if slug not in listed:
            for path in paths:
                print(f"Warning: {path.as_posix()} matches no row in README.md.")

    with README.open("w", encoding="utf-8", newline="") as file:
        file.write("".join(lines))

    solved = len(listed & solutions.keys())
    print(f"Solved {solved} of {len(listed)} problems.")


if __name__ == "__main__":
    main()
