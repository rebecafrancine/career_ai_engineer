from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="Career AI Agents for Data Engineers")

app.include_router(router)


@app.get("/")
def health_check():
    return {"status": "ok"}