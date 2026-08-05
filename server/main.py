from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Person(BaseModel):
    id: int
    name: str


persons: list[Person] = []


@app.get("/")
def read_root():
    return "Hello dev, you're doing great. Keep learning"


@app.get("/persons")
def get_persons():
    return persons


@app.post("/persons")
def add_person(person: Person):
    persons.append(person)
    return person
