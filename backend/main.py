from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import cohere
import os
from dotenv import load_dotenv

load_dotenv()
COHERE_API_KEY = os.getenv("COHERE_API_KEY")

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
async def root():
    return {"message": "Backend is running!"}

co = cohere.Client(COHERE_API_KEY)

class InvestorProfile(BaseModel):
    age: str
    income: str
    risk: str

class AskRequest(BaseModel):
    question: str
    profile: InvestorProfile

@app.post("/api/ask")
async def ask_question(data: AskRequest):
    prompt = (
        f"The user is a {data.profile.age}-year-old investor with a monthly income of ₹{data.profile.income}, "
        f"and a risk tolerance of {data.profile.risk}. "
        f"They asked: '{data.question}'.\n\nProvide a clear, simple, and helpful financial answer."
    )

    try:
        response = co.generate(
            model="command-r-plus",
            prompt=prompt,
            max_tokens=300,
            temperature=0.7,
        )
        return {"answer": response.generations[0].text.strip()}
    except Exception as e:
        return {"answer": f"Error from AI assistant: {str(e)}"}
