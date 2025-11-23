from functools import lru_cache
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

from sentiment_analysis.core.config import settings


Base=declarative_base()

# logg 

@lru_cache(maxsize=1)
def get_postgres_engine():

    """
    Create and return a SQLAlchemy engine connected to the PostgreSQL database
    """
    return  create_engine(settings.POSTGRES_URL, echo=True)


engine=get_postgres_engine()
Session=sessionmaker(autocommit=False, autoflush=False, bind=engine)



def get_db():
    db=Session()
    try:
        yield db          
    finally:
        db.close() 
