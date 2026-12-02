# Evening 8 take-home: the Personal Doubts Inventory made clear (the Evening 8 debrief, 2 December 2026).
# The host mom read "5-10 scriptures" as "5-10 doubts". Now the goal comes first (two or three doubts
# that matter), the scripture list is only the way in, "take twenty minutes and see what shows up",
# and an optional one-to-one walk-through with a parent there.
import copy
import sys

import docx

sys.stdout.reconfigure(encoding="utf-8")
PATH = "handouts/FotH Pilot Session 11 Homework Handout DRAFT v1.docx"
d = docx.Document(PATH)
P = d.paragraphs
head = next(p for p in P if p.text.startswith("1. The homework practice"))
body = next(p for p in P if p.text.startswith("The Personal Doubts Inventory, twenty minutes once"))


def set_runs(p, parts):
    """parts: list of (text, bold, italic). Reuses the first run's formatting."""
    proto = copy.deepcopy(p.runs[0]._r)
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    for text, bold, italic in parts:
        r = copy.deepcopy(proto)
        p._p.append(r)
        run = docx.text.run.Run(r, p)
        run.text = text
        run.bold = bold
        run.italic = italic


set_runs(body, [
    ("The Personal Doubts Inventory: twenty minutes, and see what shows up. ", True, None),
    ("The goal is two or three doubts that matter, the ones in the way of hearing and obeying. List 5–10 "
     "scriptures you say you believe; rate your trust in each, 1–5; for the lowest two or three, write the doubt "
     "in one sentence and sit with it. Take more time if it needs it. ", None, None),
    ("Optional: if one weighs heavily, ask someone to walk you through Any Doubts?, with a parent there.",
     None, True),
])
from docx.shared import Pt
# The longer inventory needs two more lines: tighten the four section headings (space before 8pt to 4pt).
h2 = d.styles["Heading 2"]
h2.paragraph_format.space_before = Pt(4)
h2.paragraph_format.space_after = Pt(2)
bt = d.styles["Body Text"]  # and the body paragraphs, 9pt to 6pt before and after
bt.paragraph_format.space_before = Pt(6)
bt.paragraph_format.space_after = Pt(6)
d.save(PATH)
print("saved", PATH)
