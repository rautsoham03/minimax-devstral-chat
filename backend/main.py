from fastapi import FastAPI
from pydantic import BaseModel
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


OLLAMA_URL = "http://localhost:11434/api/generate"

class ChatRequest(BaseModel):
    prompt: str

def call_model(model, prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 200
            }
        }
    )
    response.raise_for_status()
    return response.json()["response"]

@app.post("/chat")
def chat(req: ChatRequest):
    planner_prompt = f"""
You are a planning AI.
Break the request into at most 5 concise steps.
Do NOT implement.
Only return a numbered list.

Request:
{req.prompt}
"""
    plan = call_model("phi3:mini", planner_prompt)

    executor_prompt = f"""
You are an implementation AI.
Using the plan below, provide a short response
in at most 5 bullet points.
Each bullet should be one line.

PLAN:
{plan}

USER REQUEST:
{req.prompt}
"""
    final_response = call_model("qwen2.5:1.5b", executor_prompt)

    return {
        "plan": plan,
        "final_response": final_response
    }
