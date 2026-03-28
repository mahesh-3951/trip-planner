from fastapi import FastAPI
from routes.trip import router
from rag.retriever import load_data

app = FastAPI()

load_data()

app.include_router(router)

@app.get("/")
def home():
    return {"status": "running"}