import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def call_model(model_name, prompt):
    """
    Calls an Ollama model and returns the generated response text.
    """
    response = requests.post(
        OLLAMA_URL,
        json={
    "model": model_name,
    "prompt": prompt,
    "stream": False,
    "options": {
        "num_predict": 250
    }
}

    )
    response.raise_for_status()
    return response.json()["response"]


if __name__ == "__main__":
    # User input (you can change this)
    user_prompt = "Build a simple login system for a web application"

    # -------- STEP 1: PLANNER (MiniMax role simulated by phi3:mini) --------
    planner_prompt = f"""
You are a planning AI.

Break the following request into at most 5 clear, high-level steps.
Do NOT write code.
Keep each step concise.
Only return a numbered plan.

Request:
{user_prompt}
"""

    plan = call_model("phi3:mini", planner_prompt)

    print("\n================ PLAN (Planner Model) ================\n")
    print(plan)

    # -------- STEP 2: EXECUTOR (Devstral role simulated by llama3.1:8b) --------
    executor_prompt = f"""
You are an implementation AI.

Use the plan below to provide a concise explanation.
Limit your response to 6–8 bullet points.

PLAN:
{plan}

USER REQUEST:
{user_prompt}
"""

    final_response = call_model("qwen2.5:1.5b", executor_prompt)

    print("\n================ FINAL RESPONSE (Executor Model) ================\n")
    print(final_response)
