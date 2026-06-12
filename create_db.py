from config import RESOLUTION_PAGES_URL, REPORT_PAGES_URL
from sqlalchemy.orm import Session
from scrapper.scrapper import collect_pdfs
from scrapper.http import create_session
from db.connection import engine

def main():
    http_session = create_session()

    with Session(engine) as db_session:

        collect_pdfs(
            http_session=http_session,
            db_session=db_session,
            collection_link=RESOLUTION_PAGES_URL,
            doc_type="resolution"
        )

        collect_pdfs(
            http_session=http_session,
            db_session=db_session,
            collection_link=REPORT_PAGES_URL,
            doc_type="report"
        )


if __name__ == "__main__":
    main()