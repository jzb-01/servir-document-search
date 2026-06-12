import re
from pathlib import Path

# ----------------------------
# CONFIG
# ----------------------------

BASE_DIR = Path(__file__).resolve().parent

INSTANCE_DIR = BASE_DIR / "instance"
DB_PATH = INSTANCE_DIR / "documents.db"

BASE_URL = "https://www.gob.pe"

RESOLUTION_PAGES_URL = (
    "https://www.gob.pe/institucion/servir/"
    "colecciones/1680-tribunal-del-servicio-civil-sala-1?sheet="
)

REPORT_PAGES_URL = (
    "https://www.gob.pe/institucion/servir/"
    "colecciones/57415-informes-tecnicos-gpgsc-ano-2025?sheet="
)

PDF_CROP_RESOLUTION = (69.2, 90.4, 535.2, 705.7)
PDF_CROP_REPORT = (69.2, 95.4, 535.2, 710.7)

PATTERN = re.compile(
    r"\b("
    r"procesos?\s+(administrativos?\s+)?disciplinarios?"
    r"|procedimientos?\s+(administrativos?\s+)?disciplinarios?"
    r"|r[eé]gimen(?:es)?\s+(administrativos?\s+)?disciplinarios?"
    r")\b",
    re.IGNORECASE,
)

TARGET_COUNT = 300

PAGE_SIZE = 20

SNIPPET_SIZE = 80


