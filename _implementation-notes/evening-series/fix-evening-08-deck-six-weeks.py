# Evening 8 deck: the Christmas break is six weeks (John, 29 November 2026).
# Evening 9 restarts Tuesday 12 January 2027; Evening 10 follows on Tuesday 26 January.
# Replaces the two take-home pictures (slides 14, 15) with crops of the new sheet, and carries
# the dates and the second check-in into slides 13, 15, 18 and the notes of 4, 13, 14, 15, 17.
# Usage: python fix-evening-08-deck-six-weeks.py <new take-home pdf> <scratch dir>
import sys

import pymupdf
from PIL import Image
from pptx import Presentation
from pptx.util import Emu

sys.stdout.reconfigure(encoding="utf-8")
DECK = "FotH Evening Session 11 Slides DRAFT v1.pptx"
PDF, TMP = sys.argv[1], sys.argv[2]
DPI = 165
Z = DPI / 72.0

page = pymupdf.open(PDF)[0]
pix = page.get_pixmap(dpi=DPI)
img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def crop(y0, y1, x0=66, x1=545):
    return img.crop((int(x0 * Z), int(y0 * Z), int(x1 * Z), int(y1 * Z)))


rhythm = crop(55, 288)    # title, the top line, the six-week grid, "invitation to return"
parts = crop(288, 718)    # sections 1 to 5

prs = Presentation(DECK)
S = list(prs.slides)


def swap_picture(s, im, name, max_w, max_h, top=1463040):
    old = next(sh for sh in s.shapes if sh.shape_type == 13 and sh.name == "Picture 90")
    old._element.getparent().remove(old._element)
    path = "%s\\%s.png" % (TMP, name)
    im.save(path)
    r = min(max_w / im.width, max_h / im.height)
    w, h = int(im.width * r), int(im.height * r)
    new = s.shapes.add_picture(path, Emu((prs.slide_width - w) // 2), Emu(top), Emu(w), Emu(h))
    new.name = "Picture 90"
    print(name, im.size, "->", round(w / 914400, 2), "x", round(h / 914400, 2), "in")


def shape(s, name):
    return next(sh for sh in s.shapes if sh.name == name)


def replace_in_runs(tf, old, new):
    hit = 0
    for p in tf.paragraphs:
        for r in p.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                hit += 1
    assert hit == 1, (old, hit)


def replace_notes(s, old, new):
    tf = s.notes_slide.notes_text_frame
    t = tf.text
    assert t.count(old) == 1, (old, t.count(old))
    tf.text = t.replace(old, new)


# Slide 4 notes
replace_notes(S[3], "Heart Bible Study opens January;",
              "Heart Bible Study opens on Tuesday 12 January, after six weeks apart, the longest break yet;")

# Slide 13: the second check-in and the end of the break
tf = shape(S[12], "TextBox 4").text_frame
replace_in_runs(tf, "End of week one: the check-in with your partner",
                "End of week one, and again at the end of week three: the check-in with your partner")
replace_in_runs(tf, "Then each week of the break:", "Then each week of the break, to 12 January:")
replace_notes(S[12], "2. The check-in at the end of week one.",
              "2. The check-in at the end of week one, and once more at the end of week three, before Christmas: "
              "the break is six weeks, the longest yet.")
replace_notes(S[12], "GUARD: Name the break plainly: how long it is,",
              "GUARD: Name the break plainly: six weeks, back on Tuesday 12 January for Heart Bible Study,")

# Slide 14: the rhythm picture
swap_picture(S[13], rhythm, "e8-takehome-rhythm", 8595360, 4892040)
replace_notes(S[13], "on one grid for the weeks to January.", "on one grid for the six weeks to 12 January.")

# Slide 15: the five parts
replace_in_runs(shape(S[14], "TextBox 4").text_frame,
                "a partner expecting you at the end of week one.",
                "a partner expecting you at the end of weeks one and three.")
swap_picture(S[14], parts, "e8-takehome-parts", 10332720, 4892040)
replace_notes(S[14], "the end-of-week-one check-in;",
              "the two check-ins, at the end of week one and of week three;")
replace_notes(S[14], "the sheet has the line to write the name.",
              "the sheet has the line to write the name, and a line for who to reach over the break.")

# Slide 17 notes
replace_notes(S[16], "Evening 9, Heart Bible Study, opens January;",
              "Evening 9, Heart Bible Study, opens on Tuesday 12 January;")

# Slide 18: the divider
tb = shape(S[17], "TextBox 2").text_frame
p0 = tb.paragraphs[0]
assert p0.text == "In January", p0.text
p0.runs[0].text = "Tuesday 12 January"
for r in p0.runs[1:]:
    r.text = ""

prs.save(DECK)
print("saved", DECK)
