from fastapi import FastAPI
from app.database import Base, engine
from app.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Document Query API",
    description="API for document sentence matching and verification",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "running"}