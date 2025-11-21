from fastapi import FastAPI
import schemas
import auth

app = FastAPI()

@app.get("/")
def root():
    return {"Hello Word"}

app.include_router(auth.router)
