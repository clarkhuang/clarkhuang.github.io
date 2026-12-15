"""Pair the five narrated sections of each public lab with its storyboard."""

from pathlib import Path
import re

source = Path(__file__).resolve().parent
labs = (source / "labs.md").read_text().strip().split("\n---\n")
boards = (source / "boards.txt").read_text().splitlines()
assert len(labs) == 12 and len(boards) == 60
films = []
for i, lab in enumerate(labs):
    parts = [p for p in lab.split("\n\n") if not p.startswith("## ")]
    title, question, rule, *body = parts
    if i == 11:
        body[-2:] = [" ".join(body[-2:])]
    text = [question + " " + rule.removeprefix("**Rule.** "), *body]
    assert len(text) == 5
    scenes = []
    for j, words in enumerate(text):
        label, example = boards[i * 5 + j].split("|")
        words = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", words)
        scenes.append((label, example, words))
    films.append((title[2:], scenes))
