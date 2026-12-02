# Evening 8 (and Evening 12) Guide Card, rebuilt 2 December 2026 after the Evening 8 debrief:
# the four words with the eight steps of the full practice (IJH Vol 5 A29), leading as listening,
# the accusing voice as the place to stop. Builds the docx from its markdown with pandoc, using the
# previous card as the style reference, then tightens the spacing so it holds to one page.
# Usage (from this folder): python build-evening-08-guide-card.py <reference.docx>
import sys

import docx
import pypandoc
from docx.shared import Pt

sys.stdout.reconfigure(encoding="utf-8")
SRC = "handouts/handout-session-11-guide-card.md"
OUT = "handouts/FotH Pilot Session 11 Guide Card DRAFT v1.docx"
REF = sys.argv[1]

pypandoc.convert_file(SRC, "docx", format="markdown", outputfile=OUT,
                      extra_args=["--reference-doc=" + REF])
d = docx.Document(OUT)
for name, size, before, after in [("Normal", 10.5, None, None), ("Body Text", 10.5, 2, 2),
                                  ("First Paragraph", 10.5, 2, 2), ("Compact", 10.5, 1, 1),
                                  ("Heading 1", 17, 0, 3), ("Heading 2", 12.5, 6, 2)]:
    st = d.styles[name]
    st.font.size = Pt(size)
    if before is not None:
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
cp = d.core_properties
cp.author = ""; cp.last_modified_by = ""; cp.title = "Guiding Any Doubts?"; cp.comments = ""
d.save(OUT)
print("saved", OUT)
