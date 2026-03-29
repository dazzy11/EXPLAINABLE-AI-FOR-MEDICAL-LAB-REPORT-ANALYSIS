from fastapi import APIRouter, UploadFile, File, Form
from typing import List
import base64

from app.services.prompt_builder import build_prompt
from app.services.ollama_service import run_ollama

router = APIRouter()


@router.post("/analyze")
async def analyze(
    name: str = Form(...),
    files: List[UploadFile] = File(...)
):

    texts = []
    images = []

    for file in files:

        content = await file.read()

        if file.filename.endswith(".txt"):
            texts.append(content.decode())

        else:
            img = base64.b64encode(content).decode()
            images.append(img)

    prompt = build_prompt(name, texts, len(images))

    result = run_ollama(prompt, images)

    return result