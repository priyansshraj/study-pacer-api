from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./study_pacer.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread":False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base (DeclarativeBase):
    pass

# Dependency to get a DB session for each API request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()