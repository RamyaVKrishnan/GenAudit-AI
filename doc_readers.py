import pandas as pd
from PyPDF2 import PdfReader
from docx import Document

# STREAMING_CHUNK: Reading PDF file contents securely
def extract_text_from_pdf(file):
    try:
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
        return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

# STREAMING_CHUNK: Reading DOCX file contents securely
def extract_text_from_docx(file):
    try:
        doc = Document(file)
        return "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        return f"Error reading DOCX: {str(e)}"

# STREAMING_CHUNK: Parsing Excel and CSV spreadsheets safely
def extract_text_from_tabular(file, file_type):
    try:
        if file_type == 'csv':
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)
        return df.to_string(index=False)
    except Exception as e:
        return f"Error reading table: {str(e)}"

# STREAMING_CHUNK: Dynamic routing of files based on extension names
def get_document_text(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith('.pdf'):
        return extract_text_from_pdf(uploaded_file)
    elif name.endswith('.docx'):
        return extract_text_from_docx(uploaded_file)
    elif name.endswith('.csv'):
        return extract_text_from_tabular(uploaded_file, 'csv')
    elif name.endswith(('.xlsx', '.xls')):
        return extract_text_from_tabular(uploaded_file, 'excel')
    else:
        return "Unsupported file format."