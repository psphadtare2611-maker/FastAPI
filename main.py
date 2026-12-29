from fastapi import FastAPI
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