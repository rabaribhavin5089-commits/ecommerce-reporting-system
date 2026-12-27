import os
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = os.getenv("DB_PORT", "3306")

def make_url(database):
    password = quote_plus(DB_PASSWORD)
    return (
        f"mysql+pymysql://{DB_USER}:{password}"
        f"@{DB_HOST}:{DB_PORT}/{database}"
    )

source_engine = create_engine(
    make_url("ecommerce_source_db"), pool_pre_ping=True
)

reporting_engine = create_engine(
    make_url("ecommerce_reporting_db"), pool_pre_ping=True
)

SourceSession = sessionmaker(bind=source_engine)
ReportingSession = sessionmaker(bind=reporting_engine)

SourceBase = declarative_base()
ReportingBase = declarative_base()