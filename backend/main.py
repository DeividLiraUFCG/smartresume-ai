from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Backend funcionando!"}

@app.post("/analyze")
def analyze_text(data: TextRequest):
    prompt = f"""
Analise o texto abaixo e responda APENAS em JSON válido com esta estrutura:

{{
  "summary": "resumo aqui",
  "category": "Educação, Saúde, Tecnologia, Finanças, Jurídico, Administrativo ou Outros",
  "key_points": ["ponto 1", "ponto 2", "ponto 3"],
  "recommendation": "recomendação prática aqui"
}}

Texto:
\"\"\"{data.text}\"\"\"
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()
    raw_text = result.get("response", "")

    try:
        parsed = json.loads(raw_text)
        return parsed
    except:
        return {
            "summary": "Erro ao interpretar resposta.",
            "category": "Outros",
            "key_points": [raw_text],
            "recommendation": "Verifique o modelo."
        }