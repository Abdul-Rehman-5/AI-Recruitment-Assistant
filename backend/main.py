from fastapi import FastAPI

from backend.routes.analyze import router as analyze_router

app = FastAPI(
    title="AI Recruitment Assistant"
)

app.include_router(analyze_router)

@app.get("/")
def home():
    return {
        "message": "AI Recruitment Assistant API Running"
    }