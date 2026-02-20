from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal,engine,Base
from models import Student, Professor

app = FastAPI()

Base.metadata.create_all(bind=engine)
# CREATES ALL THE TABLES

def get_db():
    db = SessionLocal()
    try:
        yield db
        # one session running
        # pause the execution
        # wait until the route is finished
        # resume execution
    finally:
        db.close()

# STUDENTS ROUTES
@app.get("/")
def home():
    return {"message":"Sql_orm project"}

# GET ALL STUDENTS
@app.get("/students")
def get_students(db:Session=Depends(get_db)):
    return db.query(Student).all()

# ADD NEW STUDENTS
@app.post("/students")
def add_student(name:str,age:int,course:str,db:Session=Depends(get_db)):
    student = Student(name=name,age=age,course=course)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

# UPDATE STUDENT
@app.put("/students/{student_id}")
def update_student(student_id:int,name:str,age:int,course:str,db:Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    student.name = name
    student.age = age
    student.course = course
    db.commit()
    db.refresh(student)
    return student

# DELETE STUDENT DATA
@app.delete("/students/{student_id}")
def delete_student_data(student_id:int,db:Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    db.delete(student)
    db.commit()
    db.refresh(student)
    return {"message":"student data deleted successfully"}

# PROFESSOR
@app.get("/professor")
def get_professor(db:Session=Depends(get_db)):
    return db.query(Professor).all()

@app.post("/professor")
def add_professor(name:str,subject:str,email:str,db:Session=Depends(get_db)):
    professor=Professor(pname = name,psubject=subject,pemail=email)
    db.add(professor)
    db.commit()
    db.refresh(professor)
    return professor

@app.put("/professor/{professor_id}")
def update_professor(professor_id : int,name:str,subject:str,email:str,db:Session = Depends(get_db)):
    professor = db.query(Professor).filter(Professor.pid == professor_id).first()
    professor.pname = name
    professor.psubject = subject
    professor.pemail = email
    db.commit()
    db.refresh(professor)
    return professor

@app.delete("professor/{professor_id}")
def delete_professor_data(professor_id : int,db : Session = Depends(get_db)):
    professor = db.query(Professor).filter(Professor.pid == professor_id).first()
    db.delete(professor)
    db.commit()
    db.refresh()
    return {"message":"Professor data deleted Successfully"}