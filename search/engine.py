from config import PAGE_SIZE
from sqlalchemy import text
from .query_parser import build_fts_query
from .snippets import build_snippets
from utils.text import normalize_text

# ----------------------------
# SEARCH ENGINE
# ----------------------------

def search_documents(db_session, user_query, doc_type="all", page=1):

    if not user_query or not user_query.strip():
        raise ValueError("Empty query")

    if page < 1:
        page = 1

    normalized_query = normalize_text(user_query)

    fts_query = build_fts_query(normalized_query)

    offset = (page - 1) * PAGE_SIZE

    doc_filter_sql = ""
    params = {
        "query": fts_query,
        "limit": PAGE_SIZE,
        "offset": offset,
    }

    if doc_type != "all":
        doc_filter_sql = "AND d.doc_type = :doc_type"
        params["doc_type"] = doc_type

    sql = text(f"""
        SELECT
            d.id,
            d.title,
            d.link,
            d.doc_type,
            d.content,
            bm25(documents_fts) AS score
        FROM documents_fts f
        JOIN documents d ON d.id = f.rowid
        WHERE documents_fts MATCH :query
        {doc_filter_sql}
        ORDER BY score
        LIMIT :limit OFFSET :offset
    """)

    results = db_session.execute(sql, params).fetchall()

    count_sql = text(f"""
        SELECT COUNT(*)
        FROM documents_fts f
        JOIN documents d ON d.id = f.rowid
        WHERE documents_fts MATCH :query
        {doc_filter_sql}
    """)

    total = db_session.execute(count_sql, params).scalar()

    documents = []

    for row in results:

        snippets = build_snippets(
            row.content,
            user_query
        )

        documents.append({
            "id": row.id,
            "title": row.title,
            "link": row.link,
            "doc_type": row.doc_type,
            "score": row.score,
            "snippets": snippets,
        })

    return {
        "documents": documents,
        "total": total,
        "page": page,
        "pages": (total + PAGE_SIZE - 1) // PAGE_SIZE,
    }