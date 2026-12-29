from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def greet():
    return {"message":"Hello and welcome to Paras FastAPI"}
