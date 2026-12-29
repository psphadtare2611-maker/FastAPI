# FastAPI Learning Journey

I'm currently learning **FastAPI** with **Pydantic**, **PostgreSQL** and **Docker**, and building a project alongside as I go. This repo holds my practice code and tracks my progress.

## Roadmap

- [x] First FastAPI app and route
- [x] Path and query parameters
- [x] Error handling with `HTTPException`
- [ ] Sorting student records
- [ ] Request and response validation with Pydantic
- [ ] CRUD API for student records
- [ ] PostgreSQL database
- [ ] Docker

## The project: Student API

A small API for student records. It's at an early stage: for now it only reads data, which comes from `students.json`.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Returns a welcome message |
| GET | `/student` | Returns all students |
| GET | `/student/{student_id}` | Returns one student, or a 404 error if the ID doesn't exist |
| GET | `/filter?course=Django` | Returns students in a course (upper or lower case both work); returns everyone if `course` is left out |

Example: `GET /student/S001`

```json
{
  "name": "Aarav Sharma",
  "age": 25,
  "course": "Django",
  "marks": 100,
  "email": "aarav1234@example.com"
}
```

## Run it locally

You need Python 3.10 or newer. These commands are for Windows PowerShell.

```powershell
git clone https://github.com/psphadtare2611-maker/FastAPI.git
cd FastAPI
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install "fastapi[standard]"
fastapi dev main.py
```

Then open:

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

## Files

| File | Purpose |
|------|---------|
| `main.py` | The FastAPI app and its routes |
| `students.json` | Sample student data |
