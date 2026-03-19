from fastapi import FastAPI
from app.api.restaurant_routes import router as restaurant_router

app = FastAPI(title="Restaurant API")

app.include_router(restaurant_router)


@app.get("/")
def root():
    return {"message": "Restaurant API is running"}