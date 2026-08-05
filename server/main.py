from database import SessionLocal, engine
from fastapi import FastAPI
from models import Base, Person
from pydantic import BaseModel
from sqlalchemy import select

app = FastAPI()
Base.metadata.create_all(bind=engine)


class PersonCreate(BaseModel):
    id: int
    name: str


@app.get("/")
def read_root():
    return "Hello dev, you're doing great. Keep learning"


@app.get("/persons")
def get_persons():
    db = SessionLocal()
    persons = db.scalars(select(Person)).all()
    db.close()
    return persons


@app.post("/persons")
def add_person(person: PersonCreate):
    db = SessionLocal()
    db_person = Person(
        id=person.id,
        name=person.name,
    )
    db.add(db_person)
    db.commit()
    db.close()
    return db_person
