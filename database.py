from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


sqlite_url = "sqlite:///tasks.db"

engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()
