from db.models import *
from sqlalchemy import select
from config import TARGET_COUNT, PDF_CROP_REPORT, PDF_CROP_RESOLUTION
from .parser import *
from .pdf import *
from db.repository import save_doc
import time
# ----------------------------
# SCRAPER
# ----------------------------

def collect_pdfs(http_session, db_session, collection_link, doc_type):

    existing_links = set(
        db_session.scalars(
            select(Document.link)
            .where(Document.doc_type == doc_type)
        ).all()
    )
    saved_count = len(existing_links)
    print(f"Found {saved_count} existing {doc_type} documents.")

    iteration = 1

    while saved_count < TARGET_COUNT:
        print(f"🔄 Page {iteration}")

        page_url = collection_link + str(iteration)

        try:
            links = get_page_links(http_session, page_url)
        except Exception as e:
            print(f"Error reading page {page_url}")
            print(e)
            iteration += 1
            continue

        if not links:
            print("No more pages found.")
            break

        for link in links:
            try:
                metadata = extract_pdf_metadata(http_session, link)

                if not metadata:
                    continue

                pdf_link, pdf_title = metadata

                if pdf_link in existing_links:
                    continue


                if doc_type == "resolution":
                    text = extract_resolution_pdf_text(
                        http_session,
                        pdf_link,
                        PDF_CROP_RESOLUTION,
                    )

                elif doc_type == "report":
                    text = extract_report_pdf_text(
                        http_session,
                        pdf_link,
                        PDF_CROP_REPORT,
                    )

                else:
                    continue

                if not text:
                    continue

                save_doc(
                    db_session,
                    pdf_link,
                    pdf_title,
                    text,
                    doc_type,
                )
                db_session.commit()

                saved_count += 1
                existing_links.add(pdf_link)

                print(f"✓ Saved ({saved_count}/{TARGET_COUNT}): {pdf_title}")

                if saved_count >= TARGET_COUNT:
                    print(f"Reached target of {TARGET_COUNT} documents.")
                    return

            except Exception as e:
                db_session.rollback()
                print(f"Error processing {link}")
                print(e)

            time.sleep(1)

        iteration += 1
        
        time.sleep(1)