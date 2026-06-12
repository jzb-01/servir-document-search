from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import *
from config import DB_PATH

# ----------------------------
# CREATE DATABASE
# ----------------------------

DB_PATH.parent.mkdir(parents=True, exist_ok=True)

engine = create_engine(f"sqlite:///{DB_PATH}")
Base.metadata.create_all(engine)

with engine.begin() as conn:
    conn.exec_driver_sql("""
        CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts
        USING fts5(
            normalized_content,
            content='documents',
            content_rowid='id'
        )
    """)

SessionLocal = sessionmaker(bind=engine)