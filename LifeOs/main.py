from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import requests
import os

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    message: str

@app.get("/")
def read_root():
    return FileResponse("index.html")

@app.get("/interface")
def serve_interface():
    return FileResponse("index.html")

@app.get("/ask")
def ask_ai(question: str):
    prompt = f"Tu es un assistant IA bienveillant qui aide l'utilisateur : {question}"
    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}",
            "Content-Type": "application/json",
        },
        json={
            "model": "gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7,
        },
    )
    return {"answer": response.json()["choices"][0]["message"]["content"]}

@app.post("/chat")
def chat_ai(user_message: Message):
    prompt = f"Tu es LifeOS, un assistant bienveillant qui aide l'utilisateur à organiser sa vie : {user_message.message}"
    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}",
            "Content-Type": "application/json",
        },
        json={
            "model": "gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7,
        },
    )
    return response.json()["choices"][0]["message"]["content"]
