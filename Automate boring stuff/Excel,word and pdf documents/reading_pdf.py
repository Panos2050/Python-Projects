from pypdf import PdfReader, PdfWriter

# 1. Read the original PDF file
reader = PdfReader("meetingminutes1.pdf")  # Must be in the same folder as this script

# 2. Get the first page (index 0)
first_page = reader.pages[0]

# 3. Extract and print the text from that page
text = first_page.extract_text()
print("Extracted text:")
print(text)

# 4. Create a new PDF writer (to build a new file)
writer = PdfWriter()

# 5. Add the page we just read into the new PDF
writer.add_page(first_page)

# 6. Save it to a new file
with open("new_copy.pdf", "wb") as output_file:
    writer.write(output_file)

print("New PDF saved as new_copy.pdf")
