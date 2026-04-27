from fastapi import FastAPI
from app.supabase_client import supabase

app = FastAPI(title="Meet2Action API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/supabase-test")
def supabase_test():
    return {
        "connected": supabase is not None
    }