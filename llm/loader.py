from pypdf import PdfReader

#Del documento pdf extraemos el texto y lo limpiamos
def load_cv(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def clean_text(text: str) -> str:
    return text.replace("\n", " ").strip()