# Silent Place Reading Card: moved to Evening 9's dinner (the Evening 8 debrief, John, 2 December 2026).
import sys

import docx

sys.stdout.reconfigure(encoding="utf-8")
PATH = "handouts/FotH Pilot Session 11 Reading Card DRAFT v1.docx"
d = docx.Document(PATH)
r = d.paragraphs[1].runs[0]
old = "For the reader and the leading pair, Evening 8, after the pairs."
assert r.text.startswith(old)
r.text = r.text.replace(old, "For the reader and the leading pair. Written for Evening 8; on 1 December the parents' pass "
                             "ran, so it is read at the dinner at Evening 9, Tuesday 12 January, near the end of the meal.")
d.save(PATH)
print("saved", PATH)
