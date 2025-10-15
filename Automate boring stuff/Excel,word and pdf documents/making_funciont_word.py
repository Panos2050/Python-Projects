from docx import Document

def extract_text_from_docx(filepath):
    # Load the Word file
    doc = Document(filepath)

    # Create an empty list to hold each paragraph's text
    text_list = []

    # Loop through each paragraph in the file
    for paragraph in doc.paragraphs:
        text_list.append(paragraph.text)

    # Join all paragraphs with a newline and return the final string
    return '\n'.join(text_list)

# 🔄 Change this to the path of your .docx file
filename = "panos_demo.docx"

# Call the function and print the result
print(extract_text_from_docx(filename))
