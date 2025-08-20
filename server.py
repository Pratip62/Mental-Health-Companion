from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import os, httpx

app = FastAPI(title="Mental Health API")

# CORS: in prod, replace ["*"] with your site origin(s)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

GROQ_API_KEY = os.getenv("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")

@app.get("/")
def root():
    # Helpful so hitting your root URL doesn't 404
    return {"ok": True, "service": "mental-health-api"}

@app.get("/healthz")
def healthz():
    return {"ok": True}

@app.post("/chat")
async def chat(payload: dict):
    message = (payload or {}).get("message", "")
    if not GROQ_API_KEY:
        return {"reply": "Server missing GROQ_API_KEY. Please set it on the server."}

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            r = await client.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {GROQ_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "llama3-8b-8192",  # or your chosen Groq model
                    "messages": [
                        {"role": "system", "content": "You are a compassionate mental health support assistant."},
                        {"role": "user", "content": message},
                    ],
                    "temperature": 0.6,
                },
            )
            r.raise_for_status()
            data = r.json()
            reply = data.get("choices", [{}])[0].get("message", {}).get("content", "I’m here for you.")
            return {"reply": reply}
    except Exception as e:
        return {"reply": f"Server error: {e}"}
