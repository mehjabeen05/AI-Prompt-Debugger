from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from analyzer import analyze_prompt
from scorer import score_prompt
from improver import improve_prompt

app = FastAPI()

# CORS fix (frontend ko backend access dene ke liye)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home route
@app.get("/")
def home():
    return {"message": "AI Prompt Debugger Running"}

# Debug API
@app.get("/debug")
def debug(prompt: str):

    issues = analyze_prompt(prompt)
    score = score_prompt(prompt)
    improved = improve_prompt(prompt)

    return {
        "prompt": prompt,
        "score": score,
        "issues": issues,
        "improved_prompt": improved
    }