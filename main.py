from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import database as db


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    yield


app = FastAPI(lifespan=lifespan)
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "todos": db.get_all(),
    })


@app.post("/todos")
async def create(title: str = Form(...)):
    title = title.strip()
    if title:
        db.create(title)
    return RedirectResponse("/", status_code=303)


@app.post("/todos/{todo_id}/toggle")
async def toggle(todo_id: int):
    db.toggle(todo_id)
    return RedirectResponse("/", status_code=303)


@app.post("/todos/{todo_id}/delete")
async def delete(todo_id: int):
    db.delete(todo_id)
    return RedirectResponse("/", status_code=303)
