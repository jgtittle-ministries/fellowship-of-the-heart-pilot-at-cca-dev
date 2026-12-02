# Evening 8 deck: Any Doubts? rebuilt from the full practice (the Evening 8 debrief, John, 2 December 2026).
# - New slide 164a after the Mark 9 slide: doubt as two opinions, an emotional knot (1 Kings 18:21, Elijah).
# - Slide 165: the four words with the eight steps of IJH Vol 5 A29 under them; notes rewritten.
# - New slide 165a: for the guide, leading is listening and obeying; the accusing voice is the place to stop.
# - Slide 167 (modeled): the turn in eight steps.
# - Slide 168 notes: the silent place moved to Evening 9's dinner.
# - Slide 170: the inventory bullet; new slide 170a: the Personal Doubts Inventory, walked bullet by bullet.
# - Slides 171-172: fresh crops of the new take-home sheet.
# Usage: python fix-evening-08-deck-any-doubts-rebuild.py <new take-home pdf> <scratch dir>
import copy
import sys

import pymupdf
from PIL import Image
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Emu, Pt

sys.stdout.reconfigure(encoding="utf-8")
DECK = "FotH Evening Session 11 Slides DRAFT v1.pptx"
PDF, TMP = sys.argv[1], sys.argv[2]
prs = Presentation(DECK)
S = list(prs.slides)
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}


def shape(s, name):
    return next(sh for sh in s.shapes if sh.name == name)


def set_lines(tf, lines, size):
    """lines: [(marker, text)]. Rebuilds the paragraphs from the first one's formatting (bold marker, plain text)."""
    proto = copy.deepcopy(tf.paragraphs[0]._p)
    for p in list(tf.paragraphs):
        p._p.getparent().remove(p._p)
    body = tf._txBody
    for marker, text in lines:
        p = copy.deepcopy(proto)
        body.append(p)
    for (marker, text), para in zip(lines, tf.paragraphs):
        runs = para.runs
        runs[0].text, runs[1].text = marker, text
        for r in runs[2:]:
            r._r.getparent().remove(r._r)
        for r in para.runs:
            r.font.size = Pt(size)


def set_title(s, text):
    tf = shape(s, "TextBox 2").text_frame
    runs = tf.paragraphs[0].runs
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""


def set_num(s, text):
    tf = shape(s, "SlideNum").text_frame
    runs = tf.paragraphs[0].runs
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""


def replace_notes(s, old, new):
    tf = s.notes_slide.notes_text_frame
    t = tf.text
    assert t.count(old) == 1, (old, t.count(old))
    tf.text = t.replace(old, new)


def dup_after(src, after_slide):
    """Copy src (shapes, background, images) to a new slide placed right after after_slide."""
    new = prs.slides.add_slide(src.slide_layout)
    for sh in list(new.shapes):
        sh._element.getparent().remove(sh._element)
    bg = src._element.cSld.find("{http://schemas.openxmlformats.org/presentationml/2006/main}bg")
    if bg is not None:
        new._element.cSld.insert(0, copy.deepcopy(bg))
    tree = new.shapes._spTree
    for sh in src.shapes:
        tree.append(copy.deepcopy(sh._element))
    for blip in new._element.iter("{%s}blip" % NS["a"]):
        rid = blip.get("{%s}embed" % NS["r"])
        part = src.part.related_part(rid)
        blip.set("{%s}embed" % NS["r"], new.part.relate_to(part, RT.IMAGE))
    # the notes master has no body placeholder to clone, so copy the source slide's notes shapes
    ntree = new.notes_slide.shapes._spTree
    for sh in list(new.notes_slide.shapes):
        sh._element.getparent().remove(sh._element)
    for sh in src.notes_slide.shapes:
        ntree.append(copy.deepcopy(sh._element))
    ids = prs.slides._sldIdLst
    el = ids[-1]
    ids.remove(el)
    pos = list(prs.slides).index(after_slide) + 1
    ids.insert(pos, el)
    return new


def drop_pictures_widen(s):
    """A text-only slide: remove the side picture and give the body the full width."""
    for sh in [sh for sh in s.shapes if sh.shape_type == 13]:
        sh._element.getparent().remove(sh._element)
    shape(s, "TextBox 4").width = Emu(int(11.5 * 914400))


# ---- John's own edit in OneDrive (1 December, not yet in the repo): the bridge slide drops "from your chair" ----
bridge = shape(S[8], "TextBox 4").text_frame.paragraphs[0].runs[1]
assert bridge.text.startswith("Take the practice card from your chair — ")
bridge.text = bridge.text.replace("Take the practice card from your chair — ", "Take the practice card — ")


# ---- slide 164a: what doubt is -------------------------------------------------------------------
mark9, practice, modeled, silent, homework = S[6], S[7], S[9], S[10], S[12]
frame = dup_after(mark9, mark9)
set_title(frame, "Doubt — Limping Between Two Opinions")
set_lines(shape(frame, "TextBox 4").text_frame, [
    ("•  ", "In scripture, doubt is mostly being double-minded: two opinions at once (James 1:6–8)"),
    ("•  ", "A doubt is an emotional knot. It ties up the energy we spend limping between the two"),
    ("•  ", "That energy soaks up our capacity to hear God and obey him"),
    ("•  ", "So tonight we go straight at the knot, and bring it to Jesus, as the father did"),
], 22)
q = shape(frame, "TextBox 6").text_frame.paragraphs
q[0].runs[0].text = "1 KINGS 18:21"
q[1].runs[0].text = ("“How long will you go limping between two different opinions? "
                     "If the LORD is God, follow him; but if Baal, then follow him.”")
for r in q[1].runs[1:]:
    r.text = ""
set_num(frame, "164a")
frame.notes_slide.notes_text_frame.text = (
    "E8 · 7:12–7:16 · LEAD: CONTENT PRESENTER\n"
    "BEATS: 1. Before the four words, the frame (the Evening 8 debrief, John, 2 December): in scripture, doubt is "
    "mostly being double-minded, holding two opinions at once. 2. Elijah, on Carmel, just before he faced the 450 "
    "prophets of Baal: 'How long will you go limping between two different opinions?' (1 Kings 18:21). 3. A doubt "
    "is an emotional knot: it ties up the energy we spend limping between the two, and that energy soaks up our "
    "capacity to hear and obey God. So we go straight at the knot. 4. Say it more than once tonight: here, before "
    "each walk-through, and at the merge.\n"
    "GUARD: A sentence or two, not a word study. Honest questions are welcome; the knot is what we are after.")

# ---- slide 165: the four words, the eight steps ---------------------------------------------------
drop_pictures_widen(practice)  # the whole practice on one slide: readable beats the photo
set_title(practice, "The Any Doubts? Practice — Four Words, Eight Steps")
set_lines(shape(practice, "TextBox 4").text_frame, [
    ("1   ", "NAME — say the truth to them, by name. “Any doubts?” “What’s the doubt?” One plain sentence"),
    ("2   ", "EXAGGERATE — “Make that doubt bigger.” Not endorsing it: bringing it into the light"),
    ("3   ", "SIT — “What do you feel with it?” Where is it in your body? How big? A color, a sound, a weight? "
           "Let the feeling grow; stay with it"),
    ("4   ", "RE-READ — the truth again, the same words, by name. “Any doubts now?” Round again, or close"),
    ("•  ", "Two kinds of doubt: what God has said — this practice; whether I heard him — the How Did You Know? checks"),
    ("•  ", "Stop at an accusing voice: “no condemnation” (Romans 8:1)"),
], 21)
replace_notes(practice, "4. Whiteboard walk: NAME (specific, not abstract) / EXAGGERATE (expose the brake, not endorse it) / "
              "SIT (feel it, 10–15s) / RE-READ (the Spirit works; you notice).",
              "4. Whiteboard walk, the four words with the eight steps of the full practice under them (rebuilt 2 December "
              "after the Evening 8 debrief): NAME = 1 say the truth to them by name ('[Name], hear this: ...'), 2 'Any "
              "doubts?' (if 'no' comes fast, once: 'Are you sure?'), 3 'What's the doubt?' in one plain sentence; "
              "EXAGGERATE = 4 'Make that doubt bigger'; SIT = 5 'What do you feel with that doubt?', then, as the Spirit "
              "leads, make the knot visible: where in your body, how big, a color, a sound, a weight; 6 'Let that feeling "
              "get bigger; stay with it', in silence; RE-READ = 7 the truth again, the same words, by name; 8 'Any doubts "
              "now?': round again from step 3 with what is left, or close ('Thank you. I'm [name], your brother' or "
              "sister, and a short prayer). Never press for 'no more doubts'.")
replace_notes(practice, "SUB: In the parents' pass, John brings HIS OWN real, small doubt — never a fake one. "
              "If a leader cannot bring one honestly, walk the four steps only.",
              "SUB: In the parents' pass, John brings HIS OWN real, small doubt — never a fake one. If a leader cannot "
              "bring one honestly, walk the steps only.\nSOURCE: IJH Volume 5, A29, Any Doubts Process. The questions "
              "about the body (where, how big, color, sound, weight) are John's, from leading it on 1 December.")

# ---- slide 165a: for the guide --------------------------------------------------------------------
guide = dup_after(practice, practice)
drop_pictures_widen(guide)
set_title(guide, "For the Guide — Leading Is Your Practice Too")
set_lines(shape(guide, "TextBox 4").text_frame, [
    ("•  ", "You listen twice: to the person, and to the Holy Spirit"),
    ("•  ", "The steps are the frame. Ask the questions he prompts; do what he shows you: when to go round again, "
            "slow down, or stop"),
    ("•  ", "Only the fixed words stay fixed: the truth said by name, and “Any doubts?”"),
    ("•  ", "Stop at an accusing voice: “Who do you think you are?” “This isn’t for you.” "
            "Don’t make it bigger. Say: “There is therefore now no condemnation for those who are in Christ "
            "Jesus” (Romans 8:1). Pray, and end there"),
    ("•  ", "Pass anytime, for the one with the doubt and for the guide"),
], 22)
set_num(guide, "165a")
guide.notes_slide.notes_text_frame.text = (
    "E8 · 7:12–7:16 · LEAD: CONTENT PRESENTER\n"
    "BEATS: 1. Make this crystal clear (John, the Evening 8 debrief, 2 December): leading Any Doubts? is itself a "
    "practice of listening to the Holy Spirit and obeying, in which questions to ask and how to meet what shows up "
    "in the one bringing the doubt. 2. The steps are the frame, not a checklist; the questions about the knot are "
    "offered, to be asked as he prompts. 3. The first thing a guide must recognize is the accusing voice. An honest "
    "doubt is about what God said ('I doubt he hears me about my brother'). An accusing voice is about the person, "
    "and it condemns: it sounds like a verdict, not a question, and leaves someone smaller and ashamed. Stop there: "
    "don't make it bigger, don't argue with it; say Romans 8:1 over them, pray briefly, end, and tell John. "
    "4. Pass anytime, and passing holds for leading too: the easiest pass is a swap with your partner.\n"
    "GUARD: Not therapy. Anything bigger than the practice, a crisis of faith or a wound underneath, is blessed and "
    "followed up by an adult within the week. A guest who asks to go through it is guided by an adult they trust, "
    "never a teen.")

# ---- slide 167: the turn, modeled -----------------------------------------------------------------
lines = [(m, t) for m, t in [(p.runs[0].text, "".join(r.text for r in p.runs[1:]))
                             for p in shape(modeled, "TextBox 4").text_frame.paragraphs]]
set_lines(shape(modeled, "TextBox 4").text_frame, [
    ("1   ", "“[Name], hear this: ‘[the verse].’”  “Any doubts?”  “What’s the doubt?”"),
    ("2   ", "“Make that doubt bigger. Say it stronger.”"),
    ("3   ", "“What do you feel with it?” Where? How big? A color, a sound, a weight? Let it grow; stay with it"),
    ("4   ", "The truth again, the same words. “Any doubts now?” Round again, or close: “Thank you.”"),
    lines[4], lines[5],
], 21)
replace_notes(modeled, "2. The turn: partner reads; 'the doubt I am holding is ___'; gentle exaggerate; sit 10–20s; re-read; "
              "'what I notice this time is ___'.",
              "2. The turn, eight steps (rebuilt 2 December): the truth said to them by name; 'Any doubts?'; 'What's "
              "the doubt?'; 'Make it bigger'; 'What do you feel with it?' and, as the Spirit leads, where, how big, "
              "what color, sound, weight; 'Let the feeling grow; stay with it'; the truth again, the same words; 'Any "
              "doubts now?', round again or close. On 1 December: John led each parent, and the parents led John from "
              "the guide card.")

# ---- slide 168: the silent place -------------------------------------------------------------------
tf = silent.notes_slide.notes_text_frame
tf.text = tf.text + ("\n1 DECEMBER: the parents' pass ran, so the silent place did not; the Evening 8 debrief moved it "
                     "to the dinner at Evening 9, Tuesday 12 January.")

# ---- slide 170: homework; slide 170a: the inventory -----------------------------------------------
hw = shape(homework, "TextBox 4").text_frame.paragraphs[0]
hw.runs[1].text = ("Week one: the Personal Doubts Inventory — twenty minutes, and see what shows up: two or three "
                   "doubts that matter. Never turned in")
replace_notes(homework, "1. Week one, the Personal Doubts Inventory (H11.2): twenty minutes once; list 5–10 scriptures you "
              "say you believe, rate your honest trust in each, write one specific sentence on the two or three lowest. "
              "No shame, just data; nobody ever sees it.",
              "1. Week one, the Personal Doubts Inventory: the next slide walks it, bullet by bullet.")
inv = dup_after(homework, homework)
drop_pictures_widen(inv)
set_title(inv, "The Personal Doubts Inventory")
set_lines(shape(inv, "TextBox 4").text_frame, [
    ("•  ", "The goal: two or three doubts that matter most, the ones in the way of hearing and obeying God"),
    ("•  ", "Jot down 5–10 scriptures you say you believe. A quick list"),
    ("•  ", "Rate each: 1 (I don’t really trust this) to 5 (I trust it fully)"),
    ("•  ", "The two or three lowest: write the doubt in one plain sentence, “I doubt he ___,” and sit with it. "
            "What does it feel like? Where?"),
    ("•  ", "Twenty minutes, and see what shows up. More if it needs it. No one sees the list"),
    ("•  ", "Optional: if one weighs heavily, ask someone to walk you through Any Doubts?, with a parent there"),
], 22)
set_num(inv, "170a")
inv.notes_slide.notes_text_frame.text = (
    "E8 · 7:56–8:02 · LEAD: CONTENT PRESENTER\n"
    "BEATS: 1. Walk it aloud, one bullet at a time, and ask a question at each to make sure it is clear (the Evening 8 "
    "debrief, 2 December: the questions were about this). 2. Say the goal "
    "first: two or three doubts that matter. The list of scriptures is only the way in ('5–10' is scriptures, "
    "not doubts). 3. 'Take twenty minutes and see what shows up': more if it needs it; twenty is enough. "
    "4. The optional walk-through: one to one, with a parent there; go gently; anyone can stop; and if a doubt "
    "sounds like an accusing voice, stop and pray.\n"
    "GUARD: No shame, just data. The list is theirs; no one sees it.")

# ---- slides 171-172: fresh crops of the new take-home ----------------------------------------------
page = pymupdf.open(PDF)[0]
DPI = 165
Z = DPI / 72.0
pix = page.get_pixmap(dpi=DPI)
img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def y_of(text, edge):
    r = page.search_for(text)
    assert r, text
    return r[0].y0 if edge == "top" else r[0].y1


top_rhythm = y_of("Take-Home Sheet", "top") - 6
bot_rhythm = y_of("invitation to return", "bottom") + 5
top_parts = y_of("1. The homework practice", "top") - 6
bot_parts = page.search_for("Week six")[-1].y1 + 6  # the last one: the first is in the rhythm table
crops = {"rhythm": img.crop((int(66 * Z), int(top_rhythm * Z), int(545 * Z), int(bot_rhythm * Z))),
         "parts": img.crop((int(66 * Z), int(top_parts * Z), int(545 * Z), int(bot_parts * Z)))}
S2 = list(prs.slides)
for s, key in [(S2[S2.index(inv) + 1], "rhythm"), (S2[S2.index(inv) + 2], "parts")]:
    old = next(sh for sh in s.shapes if sh.shape_type == 13 and sh.name == "Picture 90")
    box_w, box_h, top = old.width, old.height, old.top
    max_h = Emu(int(6.9 * 914400)) - top  # stop above the caption line at 6.95in
    old._element.getparent().remove(old._element)
    im = crops[key]
    path = "%s\\%s.png" % (TMP, key)
    im.save(path)
    r = min(Emu(max(box_w, 9000000)) / im.width, max_h / im.height)
    w, h = int(im.width * r), int(im.height * r)
    new = s.shapes.add_picture(path, Emu((prs.slide_width - w) // 2), Emu(top), Emu(w), Emu(h))
    new.name = "Picture 90"
    print(key, im.size, "->", round(w / 914400, 2), "x", round(h / 914400, 2), "in")

prs.save(DECK)
print("saved", DECK, "slides:", len(prs.slides))
