import io
import pdfplumber
from .http import get
from config import PATTERN

# ----------------------------
# PDF EXTRACTION
# ----------------------------

def extract_resolution_pdf_text(session, pdf_url, crop_area):
    response = get(session, pdf_url)

    try:
        with pdfplumber.open(io.BytesIO(response.content)) as pdf:
            text = ""

            for i, page in enumerate(pdf.pages):
                cropped_text = page.crop(crop_area).extract_text() or ""

                if i == 0 and PATTERN.search(cropped_text) is None:
                    return None

                text += cropped_text

            return text.strip()

    except Exception as e:
        print(f"Resolution PDF error: {pdf_url}")
        print(e)
        return None


def extract_report_pdf_text(session, pdf_url, crop_area):
    response = get(session, pdf_url)

    try:
        with pdfplumber.open(io.BytesIO(response.content)) as pdf:
            text = ""

            for page in pdf.pages:
                text += page.crop(crop_area).extract_text() or ""

            return text.strip()

    except Exception as e:
        print(f"Report PDF error: {pdf_url}")
        print(e)
        return None
