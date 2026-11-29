# Evening 8 take-home: cut "5. Two sentences of preparation" (John, 29 November 2026).
# Evening 9's take-home, handed out on 12 January, already asks for the sentences before Spiritual
# Styles; the Evening 8 sheet asked eight weeks early. With the room it frees, the page gets its
# usual margins and spacing back.
# Usage: python fix-evening-08-takehome-cut-prep.py <in.docx> <out.docx>
import sys
import docx
from docx.shared import Pt, Emu

sys.stdout.reconfigure(encoding="utf-8")
d = docx.Document(sys.argv[1])
P = d.paragraphs
assert P[-2].text == "5. Two sentences of preparation", P[-2].text
assert P[-1].text.startswith("Before Spiritual Styles"), P[-1].text
for p in (P[-2], P[-1]):
    p._p.getparent().remove(p._p)
s = d.sections[0]
s.top_margin = s.bottom_margin = Emu(640080)          # 0.7 in, as before
d.styles["Heading 1"].paragraph_format.space_before = Emu(228600)
d.styles["Heading 2"].paragraph_format.space_before = Emu(101600)
d.styles["Body Text"].paragraph_format.space_before = Emu(114300)
d.styles["Body Text"].paragraph_format.space_after = Emu(114300)
d.save(sys.argv[2])
print("wrote", sys.argv[2])
