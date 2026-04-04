from fastapi import FastAPI
from routers import auth, issues, pulls

app = FastAPI()

app.include_router(auth.router, prefix="/auth/github", tags=["Auth"])
app.include_router(issues.router, prefix="/repos", tags=["Issues"])
app.include_router(pulls.router, prefix="/repos", tags=["Pull Requests"])


@app.get("/")
async def root():
    return {"message": "success"}