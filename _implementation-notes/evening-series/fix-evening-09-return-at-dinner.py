# Evening 9: the return questions and the quiet tally at the dinner, as at Evening 8 (John's word, 2 December 2026:
# "I told them we would be doing the same thing after the Christmas break").
# - Run sheet: the 6:00 dinner row, the welcome-back row, the debrief row, the welcome note, the homework note.
# - Take-home: section 4 becomes the Spiritual Styles inventory (the two journal sentences are now asked at dinner).
# - Deck: H2 notes (the return at dinner), H6 bullet and notes, H14 notes beat 4.
# Run from this folder; then rebuild the leader notes (tools/build-evening-leader-notes.py).
import sys

import docx
from pptx import Presentation

sys.stdout.reconfigure(encoding="utf-8")

# ---- run sheet ----
RS = "FotH Pilot Session 11a Evening Run Sheet DRAFT v1.docx"
d = docx.Document(RS)
rows = {r.cells[0].text.strip(): r for r in d.tables[0].rows}


def put(key, text):
    p = rows[key].cells[1].paragraphs[0]
    assert len(p.runs) == 1
    p.runs[0].text = text


put("6:00", "Dinner; the first table together since the break. Over the meal, John asks the return questions around the "
    "table, as at Evening 8: which practice you chose each week of the break, and why; what held; when it slipped, did "
    "you come back on your own, and did anyone remind you; which you would keep. Then the home question and the leading "
    "question. Near the end of the meal, at the table, the silent place, moved here from Evening 8: about twelve "
    "minutes, read from Evening 8's Silent Place Reading Card (settle; remember where God seemed silent; bring in the "
    "time you heard; invite Jesus in, with permission to do or say anything he wishes, about three minutes of silence; "
    "write; share, optional). The return comes first; if the table runs long, the silent place moves again. Leading "
    "team's walk-through at the table's edge if needed.")
rows["6:00"].cells[2].paragraphs[0].runs[0].text = "Household; John asks; a reader for the silent place"
put("7:08–7:18", 'The welcome-back round: one sentence each, "one thing from the break I want this room to know." A '
    "parent starts; pass is a full answer. The practices were read at dinner; this round is for anything else.")
put("8:30–9:00", "Fellowship; the room's feedback to the leaders; the five-question materials debrief, with the quiet "
    "tally of the practices chosen over the break (from the dinner answers); planning Spiritual Styles.")

P = d.paragraphs
w = next(p for p in P if p.text.startswith("The welcome is short on purpose."))
w.runs[1].text = ("One sentence each. The return questions were asked at dinner, the same four as at Evening 8, and the "
                  "debrief tallies them quietly: for each practice, how many chose it, held it, came back on their own, "
                  "were reminded, would keep it. No names. Spiritual Styles lays the tally beside the styles.")
for r in w.runs[2:]:
    r.text = ""
h = next(p for p in P if p.text.startswith("The Evening 9 sheet, with its companion page"))
old = "and two sentences of preparation for Spiritual Styles."
assert h.text.endswith(old), h.text[-80:]
h.runs[-1].text = h.runs[-1].text.replace(old, "and, before Spiritual Styles, the inventory taken online, or the "
                                          "August results.")
d.save(RS)
print("saved", RS)

# ---- take-home ----
TH = "handouts/FotH Pilot Session 11a Homework Handout DRAFT v1.docx"
d = docx.Document(TH)
P = d.paragraphs
hd = next(p for p in P if p.text == "4. Two sentences of preparation")
hd.runs[0].text = "4. Before Spiritual Styles — the inventory"
body = next(p for p in P if p.text.startswith("Before Spiritual Styles, in your journal:"))
texts = ["Take the inventory from ", "The 3 Colors of Your Spirituality", " online, or find your results from August. "
         "Guests take it fresh. Bring what it shows you to Evening 10, Tuesday 26 January.", " ", "Done:", " ", "☐"]
r = body.runs
r[0].text, r[0].italic = texts[0], None
r[1].text, r[1].italic = texts[1], True
r[2].text = texts[2]
r[3].text = ""
r[4].text = ""
r[5].text = ""
r[6].text = ""
r[7].text, r[8].text, r[9].text, r[10].text = texts[3], texts[4], texts[5], texts[6]
assert body.text.endswith("Done: ☐"), body.text
d.save(TH)
print("saved", TH)

# ---- deck ----
DECK = "FotH Evening Session 11a Slides DRAFT v1.pptx"
prs = Presentation(DECK)
S = list(prs.slides)
S[1].notes_slide.notes_text_frame.text = (
    "E9 · pre-session · DIVIDER\n"
    "On screen through dinner and as the circle forms. The first table together since the break: greet every family at "
    "the door, and welcome every walker home.\n"
    "AT DINNER (John's word, 2 December): John asks the return questions around the table, as at Evening 8: which "
    "practice you chose each week of the break, and why; what held; when it slipped, did you come back on your own, and "
    "did anyone remind you; which you would keep. Then the home question and the leading question; the silent place "
    "near the end of the meal. The return comes first.\n"
    "TALLY: at the debrief, from the dinner answers, a quiet count for each practice: how many chose it, held it, came "
    "back on their own, were reminded, would keep it. No names. Spiritual Styles lays it beside the styles.")
tb = next(sh for sh in S[5].shapes if sh.name == "TextBox 4")
last = tb.text_frame.paragraphs[-1]
assert "Spiritual Styles" in last.text, last.text
last.runs[0].text = "•  The practices were read at dinner — this round is for anything else from the break"
for x in last.runs[1:]:
    x.text = ""
S[5].notes_slide.notes_text_frame.text = (
    "E9 · 7:08–7:18 · LEAD: CONTAINER HOLDER\nBEATS:\n"
    "1. One sentence each, the arranged parent first: one thing from the break I want this room to know.\n"
    "2. Receive each with 'We hear that'; no follow-up questions.\n"
    "3. The return questions were asked at dinner. If someone starts reading their practices again, receive it "
    "warmly and keep the round moving.\n"
    "CUES: Never cold-call a teen. Ten minutes, not more.\n"
    "GUARD: Anything heavy from the break goes to a safety adult after the close, not into the circle.")
n = S[13].notes_slide.notes_text_frame
t = n.text
old = "4. Two sentences of preparation for Spiritual Styles: what you kept over the break, and what you most want to keep."
assert old in t
n.text = t.replace(old, "4. Before Spiritual Styles: the inventory, taken online, or the August results; guests take it "
                        "fresh.")
prs.save(DECK)
print("saved", DECK)
