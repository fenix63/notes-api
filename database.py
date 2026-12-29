from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite-вариант (оставлен, если понадобится запуск без Postgres):
# SQLALCHEMY_DATABASE_URL = "sqlite:///./notes.db"
SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://user:password@localhost:5432/notes_db"

# connect_args с check_same_thread — опция только для sqlite3, psycopg2 её не понимает.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_pre_ping=True,   # проверяет соединение перед выдачей из пула
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Зависимость — аналог DI в Laravel."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
