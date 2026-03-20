from fastapi import FastAPI
from llm_service import generate_code

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Code Generator API Running"}

@app.post("/generate-code")
def generate(user_requirement: str):

    code = generate_code(user_requirement)

    return {
        "requirement": user_requirement,
        "generated_code": code
    }