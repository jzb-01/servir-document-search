from sqlalchemy import text, select
from db.models import *
from utils.text import normalize_text

# --------------------------------
# CHECKS IF DOCUMENT EXISTS IN DB
# --------------------------------

def document_exists(session, link):
    stmt = select(Document).where(Document.link == link)
    return session.scalar(stmt) is not None

# ----------------------------
# SAVES DOC TO DB
# ----------------------------

def save_doc(session, link, title, content, doc_type):
    if document_exists(session, link):
        return

    document = Document(
        doc_type=doc_type,
        title=title,
        link=link,
        content=content,
        normalized_content = normalize_text(content)
    )

    session.add(document)
    session.flush()
    session.execute(
        text("""
            INSERT INTO documents_fts (rowid, normalized_content)
            VALUES (:id, :content)
        """),
        {
            "id": document.id,
            "content": document.normalized_content,
        }
    )