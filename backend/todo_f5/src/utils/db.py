from src.utils.settings import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base


Base = declarative_base()

engine = create_engine(settings.DB_CONNECTION)

LocalSession = sessionmaker(bind = engine)

def get_db():
    session = LocalSession()
    try:
        yield session

    finally:
        session.close()