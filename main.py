import os
from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq

app = FastAPI(title="QA Jigs API")

# Securely loads the API key from your environment variables
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate")
def generate_response(request: PromptRequest):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": request.prompt,
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    return {"response": chat_completion.choices[0].message.content}

@app.get("/")
def home():
    return {"message": "QA Jigs API is running!"}