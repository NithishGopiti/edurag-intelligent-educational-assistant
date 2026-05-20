from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from edurag_settings import edurag_settings

DATABASE_URL = (
    f"mysql+pymysql://{edurag_settings.MYSQL_USER}:"
    f"{edurag_settings.MYSQL_PASSWORD}@"
    f"{edurag_settings.MYSQL_HOST}:"
    f"{edurag_settings.MYSQL_PORT}/"
    f"{edurag_settings.MYSQL_DATABASE}"
)

edu_engine = create_engine(
    DATABASE_URL,
    pool_size=25,
    max_overflow=50,
    pool_pre_ping=True
)

EduSession = sessionmaker(
    bind=edu_engine,
    autocommit=False,
    autoflush=False
)
