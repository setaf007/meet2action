from fastapi import FastAPI

app = FastAPI(title="Meet2Action API")

@app.get("/health")
def health():
    return {"status": "healthy"}
