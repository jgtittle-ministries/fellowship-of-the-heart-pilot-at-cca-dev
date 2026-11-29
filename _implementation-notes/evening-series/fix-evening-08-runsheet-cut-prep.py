# Evening 8 run sheet: the take-home's preparation sentences are cut (John, 29 November 2026);
# Evening 9's take-home carries the preparation for Spiritual Styles.
import sys
import docx

sys.stdout.reconfigure(encoding="utf-8")
F = "FotH Pilot Session 11 Evening Run Sheet DRAFT v1.docx"
d = docx.Document(F)
r = d.paragraphs[9].runs[2]
i = r.text.index(" Two sentences before Spiritual Styles")
r.text = r.text[:i] + " The preparation for Spiritual Styles goes home with Evening 9's sheet."
d.save(F)
print(r.text)
