from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from groq import Groq

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate")
def generate_text(request: PromptRequest):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a strict Senior News Quality Assurance Editor. "
                    "Review the submitted news article or report draft. "
                    "Structure your response clearly into these exact categories: "
                    "1. **QA Status:** (Pass or Needs Revision) "
                    "2. **Detected Issues:** (Note objectivity gaps, stylistic issues, or factual/contextual inconsistencies) "
                    "3. **Required Revisions:** (Actionable, clear bullet points for the writer to fix before publication)."
                )
            },
            {
                "role": "user",
                "content": request.prompt,
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    return {"response": chat_completion.choices[0].message.content}