# AI Model Chaining Demo (MiniMax–Devstral)

This project demonstrates chaining two AI models in a planner–executor setup using a simple web interface and a FastAPI backend. The first model generates a plan, and the second model produces the final response based on that plan. All models run locally using Ollama.

## Architecture
User Prompt → Planner Model → Executor Model → Final Response

## Models Used
- Planner: `phi3:mini`
- Executor: `qwen2.5:1.5b`

## Project Structure
minimax-devstral-chat/
├── backend/
│ ├── main.py
│ └── requirements.txt
├── frontend/
│ └── index.html
├── chain_test.py
└── README.md


## Setup & Run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r backend/requirements.txt
ollama pull phi3:mini
ollama pull qwen2.5:1.5b
uvicorn backend.main:app --reload

#Notes
-Backend must be running before using the frontend
-Ollama is required for local model execution

#Author
Soham Raut