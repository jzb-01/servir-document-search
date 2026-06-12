from bs4 import BeautifulSoup
from urllib.parse import urljoin
from config import BASE_URL
from .http import get

# ----------------------------
# LIST PAGE
# ----------------------------

def get_page_links(session, page_url):
    response = get(session, page_url)

    soup = BeautifulSoup(response.text, "html.parser")

    elements = soup.select("a.leading-6.font-bold")

    return [
        urljoin(BASE_URL, element["href"])
        for element in elements
        if element.get("href")
    ]


# ----------------------------
# DETAIL PAGE
# ----------------------------

def extract_pdf_metadata(session, page_url):
    response = get(session, page_url)

    soup = BeautifulSoup(response.text, "html.parser")

    link = soup.select_one("a.download")
    title = soup.find("h2")

    if not link or not title:
        return None

    return link["href"], title.get_text(strip=True)