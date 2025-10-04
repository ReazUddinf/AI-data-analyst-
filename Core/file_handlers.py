import io
import pdfplumber
import pytesseract
import pandas as pd
from PIL import Image

def read_csv_bytes(b: bytes) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(b))

def read_xlsx_bytes(b: bytes) -> pd.DataFrame:
    return pd.read_excel(io.BytesIO(b))

def extract_from_pdf_bytes(b: bytes):
    dfs, texts = [], []
    with pdfplumber.open(io.BytesIO(b)) as pdf:
        for p in pdf.pages:
            texts.append(p.extract_text() or "")
            try:
                table = p.extract_table()
                if table:
                    df = pd.DataFrame(table[1:], columns=table[0])
                    dfs.append(df)
            except Exception:
                pass
    return dfs, "\n\n".join(texts)

def extract_from_image_bytes(b: bytes):
    img = Image.open(io.BytesIO(b))
    return pytesseract.image_to_string(img)
