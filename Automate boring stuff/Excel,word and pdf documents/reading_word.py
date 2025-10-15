from docx import Document

# Create a new Word document
doc = Document()

# Add a title
doc.add_heading("Document created by Panos", level=1)

# Add a normal paragraph
doc.add_paragraph("This is a normal paragraph.")

# Add styled runs in one paragraph
p = doc.add_paragraph()
p.add_run("This is bold. ").bold = True
p.add_run("This is italic. ").italic = True
p.add_run("This is underlined.").underline = True

# Add a heading level 2
doc.add_heading("Bullet List Example", level=2)

# Add a bullet list
doc.add_paragraph("Item 1", style='List Bullet')
doc.add_paragraph("Item 2", style='List Bullet')
doc.add_paragraph("Item 3", style='List Bullet')

# Add a heading for the table
doc.add_heading("Table Example", level=2)

# Add a table with 2 columns and 3 rows
table = doc.add_table(rows=3, cols=2)
table.style = 'Table Grid'

# Fill the table
table.cell(0, 0).text = "Name"
table.cell(0, 1).text = "Age"
table.cell(1, 0).text = "Panos"
table.cell(1, 1).text = "28"
table.cell(2, 0).text = "Maria"
table.cell(2, 1).text = "31"

# Save the file
doc.save("panos_demo.docx")

print("Done! File saved as panos_demo.docx")
