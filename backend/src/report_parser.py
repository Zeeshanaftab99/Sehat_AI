import fitz  
import easyocr
import os

def parse_pdf(file_path: str) -> str:
    
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text.strip()

def parse_image(image_path: str) -> str:
    
    reader = easyocr.Reader(['en'], gpu=False)
    results = reader.readtext(image_path, detail=0)
    return " ".join(results)

def parse_report(file_path: str) -> str:
    
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return parse_pdf(file_path)
    elif ext in [".png", ".jpg", ".jpeg"]:
        return parse_image(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")