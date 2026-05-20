from fastapi import FastAPI

from document_retrieval_engine import retrieve_documents
from educational_prompt_builder import build_prompt
from transformer_learning_engine import generate_learning_response

app = FastAPI()

@app.get("/health")
def health():
    return {
        "status": "edurag_platform_running"
    }

@app.post("/generate-learning-response")
def generate(payload: dict):

    retrieved_documents = retrieve_documents(
        payload["question"]
    )

    prompt = build_prompt(
        payload,
        retrieved_documents
    )

    response = generate_learning_response(prompt)

    return {
        "retrieved_documents": retrieved_documents,
        "response": response
    }
