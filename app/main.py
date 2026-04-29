from fastapi import FastAPI
from app.api.github_webhook import router as github_router

app = FastAPI(title="AutoFix Agent")

app.include_router(github_router)


@app.get("/")
def root():
    return {"message": "AutoFix Agent Running"}