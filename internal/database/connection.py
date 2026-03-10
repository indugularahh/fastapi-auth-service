
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from internal.config.config_loader import config

db_url = config.get("database")["url"]

engine = create_engine(db_url, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
