from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import os, httpx

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten to your domain in prod
    allow_methods=["*"],
    allow_headers=["*"],
)
GROQ_API_KEY = os.getenv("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")

@app.post("/chat")
async def chat(payload: dict):
    message = (payload or {}).get("message", "")
    async with httpx.AsyncClient(timeout=30) as client:
        r = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type":"application/json"},
            json={
                "model":"llama3-8b-8192",
                "messages":[
                    {"role":"system","content":"You are a compassionate mental health support assistant."},
                    {"role":"user","content":message}
                ],
                "temperature":0.6
            }
        )
        r.raise_for_status()
        data = r.json()
        reply = data.get("choices",[{}])[0].get("message",{}).get("content","I’m here for you.")
        return {"reply": reply}
