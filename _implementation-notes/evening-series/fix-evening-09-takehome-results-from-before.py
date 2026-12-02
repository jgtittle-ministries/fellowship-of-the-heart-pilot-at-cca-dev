# Evening 9: John's light edit to the take-home (OneDrive, 2 December 2026): "your results from August" becomes
# "your results from before". His saved file becomes the dev source (pass its path); the same wording is
# carried to the run sheet and the deck's H14 notes. Then rebuild the leader notes and the site materials.
# Usage (from this folder): python fix-evening-09-takehome-results-from-before.py <John's take-home .docx>
import shutil
import sys

import docx
from pptx import Presentation

sys.stdout.reconfigure(encoding="utf-8")
TH = "handouts/FotH Pilot Session 11a Homework Handout DRAFT v1.docx"
src = docx.Document(sys.argv[1])
assert any("find your results from before." in p.text for p in src.paragraphs)
shutil.copyfile(sys.argv[1], TH)
print("copied John's take-home to", TH)

RS = "FotH Pilot Session 11a Evening Run Sheet DRAFT v1.docx"
d = docx.Document(RS)
h = next(p for p in d.paragraphs if p.text.startswith("The Evening 9 sheet, with its companion page"))
r = next(r for r in h.runs if "or the August results." in r.text)
r.text = r.text.replace("or the August results.", "or the results from before.")
d.save(RS)
print("saved", RS)

DECK = "FotH Evening Session 11a Slides DRAFT v1.pptx"
prs = Presentation(DECK)
n = list(prs.slides)[13].notes_slide.notes_text_frame
assert "or the August results;" in n.text
n.text = n.text.replace("or the August results;", "or the results from before;")
prs.save(DECK)
print("saved", DECK)
