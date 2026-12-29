from fastapi import FastAPI, HTTPException, Path
import json
app = FastAPI()

@app.get("/")
def greet():
    return {"message":"Hello and welcome to Paras FastAPI"}

def get_data():
    with open("students.json", "r") as file:
        return json.load(file)

@app.get("/student")
def student():
    return get_data()

@app.get("/student/{student_id}")
def get_id(student_id:str = Path(..., description="The ID of the student to retrieve")):
    data = get_data()
    if student_id not in data:
        raise HTTPException(
            status_code=404, 
            detail="Student not found"
        )
    return data[student_id]