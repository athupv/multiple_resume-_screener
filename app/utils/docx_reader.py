import docx

def extract_text_from_docx(file_path: str) -> str:
    text = []
    try:
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            if para.text.strip():
                text.append(para.text)
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        text.append(cell.text)
    except Exception as e:
        print(f"Error reading DOCX {file_path}: {e}")
    return "\n".join(text)
