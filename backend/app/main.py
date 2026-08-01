from fastapi import FastAPI
from backend.app.routers import customer

app = FastAPI()

app.include_router(customer.router)


@app.get("/")
def home():
    return {"message": "Welcome"}

