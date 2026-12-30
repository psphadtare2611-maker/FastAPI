from fastapi import FastAPI, HTTPException, Path, Query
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


#Implementing Filters (Query parameters)
@app.get("/filter")
def filter_student(course:str = Query(None, description="show only students in this course")):
    data = get_data()
    if course is None:
        return data
    filtered = {}
    for student_id, info in data.items():
        if info["course"].lower() == course.lower():
            filtered[student_id] = info
    return filtered

SORT_FIELDS = ["marks","age","name"]
SORT_ORDER = ["asc", "desc"]


#Implementing sorting
@app.get("/sort")
def sort_students(sort_by : str,order : str):
    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code=404,
            detail=f"Invalid sort_by '{sort_by}, choose from{SORT_FIELDS}"
        )
    if order not in SORT_ORDER:
        raise HTTPException(
            status_code=404,
            detail=f"Invalid order '{order}. Choose from {SORT_ORDER}"
        )
        
        
    data = get_data()
    student = []
    for student_id, info in data.items():
        info["id"] = student_id
        student.append(info)
        
    reverse = (order == "desc")
    sorted_students = sorted(student, key=lambda s: s[sort_by],reverse=reverse)
    
    return sorted_students

#Implenting Pagination
@app.get("/paginate")
def paginate_student(page:int = Query(1, ge=1,description="Which page you want"), 
                     limit:int = Query(2, ge=1, le=100,description="How many students are on one page")):
    data = get_data()
    
    student = []
    for student_id, info in data.items():
        info['id'] = student_id
        student.append(info)
        
    start = (page-1) * limit
    end = start + limit
    page_student = student[start : end]
    total_students = len(student)
    return{
        "page" : page,
        "limit" : limit,
        "total_students" : total_students,
        "students" : page_student
    }
    