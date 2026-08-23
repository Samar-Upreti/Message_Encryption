from fastapi import FastApi
from typing import List
from pydantic import BaseModel

app = FastApi()

class record_managment(BaseModel):
    id : int
    student_name : str
    student_course : str
    srudent_contact : int

data : List[record_managment] = []

@app.post("/data")
def add_record(info : record_managment):
    data.append(info)
    return {"Record Added Successfully"}

@app.get("/data/{name}")
def search_record(name: str,id : int = 0):
    for index,(name,id) in enumerate(data):
        if name in data or id == data:
            return {"Record Found"}
    return {"No Record Found"}

@app.delete("/data/{name}")
def delete_record(name: str, id : int = 0):
    for index,name in enumerate(data):
        if name.student_name == name:
            delete = data.pop(index)
            return {"record Delete"}
    return {"No Record Found To Delete "}