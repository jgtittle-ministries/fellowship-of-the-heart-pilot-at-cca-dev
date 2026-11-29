# Evening 8 run sheet: the Christmas break is six weeks (John, 29 November 2026); Evening 9 on Tuesday 12 January 2027.
# Usage: python fix-evening-08-runsheet-six-weeks.py
import sys
import docx

sys.stdout.reconfigure(encoding="utf-8")
F = "FotH Pilot Session 11 Evening Run Sheet DRAFT v1.docx"
d = docx.Document(F)
P = d.paragraphs
assert P[5].runs[0].text == "The homework handout (Evening 8, to January)"
P[5].runs[0].text = "The homework handout (Evening 8, six weeks to Tuesday 12 January)"
assert P[7].runs[0].text == "The end-of-week-one check-in."
P[7].runs[0].text = "Two check-ins."
P[7].runs[6].text = ("practice; and once more at the end of week three, before Christmas, because the break is the "
                     "longest yet. The sheet has a line for who to reach over the break.")
assert P[9].runs[2].text.startswith("After the two weeks,")
P[9].runs[2].text = P[9].runs[2].text.replace(
    "After the two weeks, one practice a week from",
    "After the two weeks, one practice a week, weeks three to six, from").replace(
    "Two sentences before Spiritual Styles (Evening 10):",
    "Two sentences before Spiritual Styles (Evening 10, Tuesday 26 January):")
row = next(r for r in d.tables[0].rows if r.cells[0].text.startswith("7:56"))
run = row.cells[1].paragraphs[0].runs[0]
assert run.text.endswith("check-in partners named aloud.")
run.text = run.text.replace("check-in partners named aloud.",
                            "check-in partners named aloud, and who to reach over the six weeks.")
d.save(F)
print("saved", F)
