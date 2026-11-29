# Evening 8 deck: the take-home's "Two sentences of preparation" is cut (John, 29 November 2026).
# Re-shoots the two take-home pictures (slides 14, 15) from the new sheet; slide 15 becomes
# "the Four Parts", and its notes drop the preparation sentences.
# Usage: python fix-evening-08-deck-cut-prep.py <new take-home pdf> <scratch dir>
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
pix = pymupdf.open(PDF)[0].get_pixmap(dpi=DPI)
img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def crop(y0, y1, x0=66, x1=545):
    return img.crop((int(x0 * Z), int(y0 * Z), int(x1 * Z), int(y1 * Z)))


prs = Presentation(DECK)
S = list(prs.slides)


def swap_picture(s, im, name, max_w, max_h, top=1463040):
    old = next(sh for sh in s.shapes if sh.shape_type == 13 and sh.name == "Picture 90")
    old._element.getparent().remove(old._element)
    path = TMP + "\\" + name + ".png"
    im.save(path)
    r = min(max_w / im.width, max_h / im.height)
    w, h = int(im.width * r), int(im.height * r)
    new = s.shapes.add_picture(path, Emu((prs.slide_width - w) // 2), Emu(top), Emu(w), Emu(h))
    new.name = "Picture 90"
    print(name, im.size, "->", round(w / 914400, 2), "x", round(h / 914400, 2), "in")


swap_picture(S[13], crop(73, 306), "e8-takehome-rhythm", 8595360, 4892040)
swap_picture(S[14], crop(306, 722), "e8-takehome-parts", 10332720, 4892040)

title = next(sh for sh in S[14].shapes if sh.name == "TextBox 2").text_frame
runs = [r for p in title.paragraphs for r in p.runs if "Five Parts" in r.text]
assert len(runs) == 1
runs[0].text = runs[0].text.replace("Five Parts", "Four Parts")

tf = S[14].notes_slide.notes_text_frame
t = tf.text
old = "1. The five parts, in order:"
assert t.count(old) == 1
t = t.replace(old, "1. The four parts, in order:")
old = "the rest of the break, your choice from The Practices So Far; two sentences of preparation for Spiritual Styles (Evening 10)."
assert t.count(old) == 1, t
t = t.replace(old, "the rest of the break, your choice from The Practices So Far, weeks three to six. Evening 9's sheet carries the preparation for Spiritual Styles.")
tf.text = t

t14 = S[13].notes_slide.notes_text_frame
assert "The five parts are the next slide." in t14.text
t14.text = t14.text.replace("The five parts are the next slide.", "The four parts are the next slide.")

prs.save(DECK)
print("saved")
