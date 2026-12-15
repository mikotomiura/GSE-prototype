from docx import Document
from docx.shared import Pt

doc = Document()
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(12)

doc.add_heading("Declaration of interests", level=1)
doc.add_paragraph(
    "The author declares that they have no known competing financial interests "
    "or personal relationships that could have appeared to influence the work reported "
    "in this paper."
)
doc.add_paragraph("")
doc.add_paragraph(
    "Manuscript: When “no help” is not “solved”: unconsulted shares and "
    "unaided resolution in two public debugging datasets"
)
doc.add_paragraph("Author: Mikoto Miura (Independent researcher, Hiroshima, Japan)")
doc.save("declaration-of-interest.docx")
print("ok")
