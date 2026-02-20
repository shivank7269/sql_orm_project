from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# UNIVERSITY DATABASE
DATABASE_URL = "sqlite:///./university.db"
engine = create_engine(DATABASE_URL,connect_args={"check_same_thread":False})
SessionLocal  = sessionmaker(bind = engine)


Base = declarative_base()