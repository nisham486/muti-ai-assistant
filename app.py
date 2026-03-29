from fastapi import FastAPI
from agents.main_agent import handle_request

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Multi-Agent AI Running 🚀"}

@app.get("/query/")
def query(q: str):
    response = handle_request(q)
    return {"response": response}