# Evening 8 take-home: the Christmas break is six weeks (John, 29 November 2026).
# Evening 9 restarts Tuesday 12 January 2027 and Evening 10 follows on Tuesday 26 January.
# Edits the Word sheet in place, keeping its styles: a sixth week on the grid and in the
# choices, the dates on each week, a second check-in at the end of week three, and a line
# for who to reach over the break.
# Usage: python fix-evening-08-takehome-six-weeks.py <in.docx> <out.docx>
import copy
import sys

import docx

sys.stdout.reconfigure(encoding="utf-8")
d = docx.Document(sys.argv[1])
P = d.paragraphs


def retext(p, text):
    """Put text into the first run of p and empty the rest, keeping the run's formatting."""
    rs = p.runs
    rs[0].text = text
    for r in rs[1:]:
        r.text = ""


def clone_after(p, style_from=None):
    """A new paragraph right after p, with the paragraph formatting of style_from (or p), no runs."""
    src = style_from if style_from is not None else p
    new = copy.deepcopy(src._p)
    for r in new.findall(docx.oxml.ns.qn("w:r")):
        new.remove(r)
    p._p.addnext(new)
    return docx.text.paragraph.Paragraph(new, p._parent)


def run(p, text, bold=None, italic=None):
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    return r


assert P[1].runs[0].text.startswith("To January"), P[1].runs[0].text
assert P[12].runs[0].text.startswith("Week three"), P[12].runs[0].text

# The top line: how long the break is, and the two dates
P[1].runs[0].text = ("Six weeks, our longest break yet: Heart Bible Study on Tuesday 12 January, then Spiritual "
                     "Styles on the 26th. The standing practice — every day, as you can. ")

# One page still: a little less white space at the top and bottom of the page
from docx.shared import Inches
d.sections[0].top_margin = Inches(0.5)
d.sections[0].bottom_margin = Inches(0.5)
from docx.shared import Pt
d.styles["Heading 1"].paragraph_format.space_before = Pt(0)
d.styles["Heading 2"].paragraph_format.space_before = Pt(5)
d.styles["Body Text"].paragraph_format.space_before = Pt(4)
d.styles["Body Text"].paragraph_format.space_after = Pt(4)

# The grid: a sixth week
tbl = d.tables[0]
last = tbl.rows[-1]._tr
six = copy.deepcopy(last)
last.addnext(six)
row = tbl.rows[-1]
first = row.cells[0].paragraphs[0]
assert first.runs[0].text == "Week five", first.runs[0].text
first.runs[0].text = "Week six"

# Dates on the two homework weeks
retext(P[3], "1. The homework practice — week one, 2–8 December")
retext(P[8], "3. The homework practice — week two, 9–15 December")

# Two check-ins, and who to reach
retext(P[5], "2. Two check-ins with your partner")
assert P[6].runs[4].text.startswith("(named aloud"), P[6].runs[4].text
P[6].runs[4].text = "(named aloud at commissioning)"
run(P[6], " If you need someone over the break: ")
run(P[6], "________________", bold=True)
run(P[7], " Once more at the end of week three, before Christmas, because this break is the longest yet. ")
run(P[7], "Done:", bold=True)
run(P[7], " ☐")

# The weeks of your choice: four of them now, with dates
P[11].runs[2].text = (" (Any Doubts? is on it now), the one you’d really like to do. Christmas and New Year will "
                      "interrupt it; that is expected. If it slips, begin again the next day. No streaks.")
p12 = P[12]
for r in list(p12.runs):
    r._r.getparent().remove(r._r)
weeks = [("Week three", "16–22 Dec"), ("Week four", "23–29 Dec"),
         ("Week five", "30 Dec–5 Jan"), ("Week six", "6–12 Jan")]
for i, (w, dates) in enumerate(weeks):
    run(p12, w + " (" + dates + "): ", bold=True)
    run(p12, "______________  Why this one: ______________  ☐")
    if i < len(weeks) - 1:
        run(p12, "").add_break()

# The two sentences: before Spiritual Styles, with its date
P[14].runs[0].text = ("Before Spiritual Styles on 26 January, in your journal: “One thing I heard that I will act "
                      "on is ____.” And: “The practice I most wanted to keep was ____, because ____.” ")

d.save(sys.argv[2])
print("wrote", sys.argv[2])
