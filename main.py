from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import cohere
import os

app = FastAPI()

# CORS (for React Native or web frontends)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

cohere.api_key = os.getenv("COHERE_API_KEY")

@app.post("/api/ask")
async def ask(data: dict):
    question = data.get("question")
    profile = data.get("profile", {})

    if not question:
        return {"error": "Question is required"}

    prompt = f"Investor profile:\nAge: {profile.get('age')}, Income: {profile.get('income')}, Risk: {profile.get('risk')}\n\nQuestion: {question}"

    try:
        response = cohere.Client(os.environ["COHERE_API_KEY"]).generate(
            model="command",
            prompt=prompt,
            max_tokens=100
        )
        return {"answer": response.generations[0].text}
    except Exception as e:
        return {"error": str(e)}
