from sqlalchemy import Column,Integer, String
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
   #index = True is saying crate an index on this column
    name = Column(String,index = True)
    age = Column(Integer)
    course = Column(String)

class Professor(Base):
    __tablename__ = "professor"
    pid = Column(Integer,primary_key=True,index=True)
    pname = Column(String,index=True)
    psubject = Column(String)
    pemail = Column(String)