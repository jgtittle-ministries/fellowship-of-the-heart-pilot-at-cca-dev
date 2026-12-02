# Evening 8 run sheet: the Evening 8 debrief (John, 2 December 2026).
# - 7:12-7:16: doubt as two opinions; the four words over the eight steps; leading is listening; the accusing voice.
# - 7:39-7:52: what ran on 1 December; the silent place moved to Evening 9's dinner.
# - 7:56-8:02 and the homework paragraph: the inventory walked on its own slide; the optional walk-through.
# - Standing notes: the silent place; the parents-first note (what ran); a new note on the rebuilt practice.
import copy
import sys

import docx

sys.stdout.reconfigure(encoding="utf-8")
PATH = "FotH Pilot Session 11 Evening Run Sheet DRAFT v1.docx"
d = docx.Document(PATH)
t = d.tables[0]


def cell_text(ri, text):
    p = t.rows[ri].cells[1].paragraphs[0]
    assert len(p.runs) == 1
    p.runs[0].text = text


def row(start):
    return next(i for i, r in enumerate(t.rows) if r.cells[0].text.startswith(start))


cell_text(row("7:12"), "The Any Doubts? practice — teaching. First the frame: doubt is being double-minded, limping between "
          "two opinions (1 Kings 18:21), an emotional knot that ties up the energy for hearing and obeying. Then the "
          "four words over the eight steps of the full practice (Name, Exaggerate, Sit, Re-read), with the questions "
          "that make the knot visible; the two kinds of doubt (what God has said: this practice; whether I heard him: "
          "the How Did You Know? checks); and, for whoever guides, leading is listening and obeying, and the accusing "
          "voice is the place to stop. No separate demo: the walk-throughs that follow are the demonstration")
cell_text(row("7:39"), "The parents lead John through it, the same way, from the Guide Card: about 7 minutes, then 4 to "
          "talk it over. On 1 December this pass ran, and the silent place "
          "moved to the dinner at Evening 9 (the Evening 8 debrief). If the pass does not run, the silent place "
          "(Reading Card) takes this block: settle; remember where God seemed silent; bring in the time you heard; "
          "invite Jesus in, with permission to do or say anything he wishes, about three minutes of silence; write "
          "(is something blocking? the downside of a deeper connection?); share, optional")
cell_text(row("7:56"), "Homework and the Christmas send-off: the handout given out on paper and walked, not read; the "
          "Personal Doubts Inventory on its own slide, bullet by bullet, with a question at each (the goal first: two "
          "or three doubts that matter); the optional walk-through, with a parent there; the break chosen from The "
          "Practices So Far; check-in partners named aloud, and who to reach over the six weeks.")

P = d.paragraphs
hw = next(p for p in P if p.text.startswith("The homework practice, week one."))
hw.runs[2].text = ("The Personal Doubts Inventory: twenty minutes, and see what shows up. The goal is two or three "
                   "doubts that matter, the ones in the way of hearing and obeying. List 5–10 scriptures you say you "
                   "believe, rate your trust 1–5, and for the lowest two or three write the doubt in one sentence and "
                   "sit with it. Optional: if one weighs heavily, ask someone to walk you through Any Doubts?, with a "
                   "parent there. No shame. Just data.")

silent = next(p for p in P if p.text.startswith("The silent place (John's word, 13 October)."))
silent.runs[1].text = ("From the Four Connects deck, after the practice: remember a time or place where God seemed "
                       "silent; bring in the time you heard (remembered at the Garden evening); invite Jesus in with "
                       "permission to do or say anything he wishes; then write and, optionally, share. The reader uses "
                       "the Silent Place Reading Card (Leader Notes). On Evening 8 it runs only if the parents' pass "
                       "does not (the parents' meeting, 22 November). On 1 December the pass ran, so the silent place "
                       "moved to the dinner at Evening 9, Tuesday 12 January (the Evening 8 debrief): short enough to "
                       "fit, and a link into the next series.")

first = next(p for p in P if p.text.startswith("Parents first, then the parents lead John"))
first.runs[1].text = first.runs[1].text + (" On 1 December: John led each parent, and the parents led John from "
                                           "the Guide Card.")

new = copy.deepcopy(first._p)
first._p.addnext(new)
np_ = docx.text.paragraph.Paragraph(new, first._parent)
np_.runs[0].text = "Any Doubts?, rebuilt (the Evening 8 debrief, 2 December). "
np_.runs[1].text = ("The four steps alone were too thin to lead from, so the practice is back in full: the four words "
                    "over the eight steps of IJH Volume 5, A29, with the questions that make the knot visible (where "
                    "in the body, how big, a color, a sound, a weight). Doubt is framed as being double-minded, two "
                    "opinions (1 Kings 18:21), said more than once. Leading it is itself listening to the Holy Spirit "
                    "and obeying: the steps are the frame, and the guide asks what he prompts. An accusing voice is "
                    "the place to stop: Romans 8:1, a short prayer, end. Passing holds for leading too. The Guide "
                    "Card carries all of it.")
for r in np_.runs[2:]:
    r._r.getparent().remove(r._r)

d.save(PATH)
print("saved", PATH)
