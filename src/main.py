from fastapi import FastAPI
from api.resume import router

app = FastAPI(
    title="Resume Analyzer AI",
    version="1.0.0"
)

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8002)