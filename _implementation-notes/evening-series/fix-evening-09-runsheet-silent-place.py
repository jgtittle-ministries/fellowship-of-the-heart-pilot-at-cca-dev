# Evening 9 run sheet: the silent place moves to the dinner (the Evening 8 debrief, John, 2 December 2026).
import sys

import docx

sys.stdout.reconfigure(encoding="utf-8")
PATH = "FotH Pilot Session 11a Evening Run Sheet DRAFT v1.docx"
d = docx.Document(PATH)
r = next(r for r in d.tables[0].rows if r.cells[0].text.strip() == "6:00")
r.cells[1].paragraphs[0].runs[0].text = (
    "Dinner; the first table together since the break. Near the end of the meal, at the table, the silent place, "
    "moved here from Evening 8: about twelve minutes, read from Evening 8's Silent Place Reading Card (settle; "
    "remember where God seemed silent; bring in the time you heard; invite Jesus in, with permission to do or say "
    "anything he wishes, about three minutes of silence; write; share, optional). Leading team's walk-through at "
    "the table's edge if needed.")
r.cells[2].paragraphs[0].runs[0].text = "Household; a reader for the silent place"
d.save(PATH)
print("saved", PATH)
