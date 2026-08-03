from fastapi import FastAPI
from backend.app.routers import customer

app = FastAPI()

app.include_router(customer.router)


@app.get("/")
def home():
    return {"message": "Welcome"}

#REGISTERING THE ROUTER FOR ADMIN ENDPOINTS
from backend.app.routers import admin

app.include_router(admin.router)