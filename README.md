# FastAPI Learning Journey

I'm currently learning **FastAPI** with **Pydantic**, **PostgreSQL** and **Docker**, and building a project alongside as I go. This repo holds my practice code and tracks my progress.

## Roadmap

- [x] First FastAPI app and route
- [ ] Path and query parameters
- [ ] Request and response validation with Pydantic
- [ ] CRUD API for student records
- [ ] PostgreSQL database
- [ ] Docker

## The project: Student API

A small API for managing student records. It's at an early stage: there is one welcome route so far, and `students.json` holds sample data for the next endpoints.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Returns a welcome message |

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
