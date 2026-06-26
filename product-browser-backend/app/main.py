from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes import router

# Create database tables (safe if they already exist)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Browser API",
    description="Backend for browsing 200,000 products",
    version="1.0.0",
)

# Register routes
app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Product Browser Backend is running successfully 🚀"
    }