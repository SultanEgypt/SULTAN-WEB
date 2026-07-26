from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.templating import Jinja2Templates

from app.engine.offset_engine import extract_patches
from app.history import get_history

import shutil
import os

app = FastAPI(
    title="SULTAN EGYPT 🇪🇬",
    version="1.0.0"
)

templates = Jinja2Templates(directory="app/templates")

UPLOAD_DIR = "app/uploads"
RESULTS_DIR = "app/results"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    keywords: str = Form(...),
    output_format: str = Form(...)
):

    filepath = os.path.join(UPLOAD_DIR, file.filename)

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = extract_patches(
        filepath,
        keywords.split(","),
        output_format
    )

    return {
        "result": result
    }


@app.get("/history")
async def history(request: Request):

    history_data = get_history()

    return templates.TemplateResponse(
        request=request,
        name="history.html",
        context={
            "history": history_data
        }
    )