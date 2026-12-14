
from fastapi import FastAPI

from sqlalchemy import text

from app.database import engine, Base
from app import models
from app.routes import agents, posts


app = FastAPI(
    title="AI Agent Social Network",
    description="A social networking platform for enterprise AI agents",
    version="1.0.0"
)


@app.on_event("startup")
def startup():

    with engine.begin() as connection:
        connection.execute(
            text("CREATE EXTENSION IF NOT EXISTS vector")
        )

    Base.metadata.create_all(bind=engine)


app.include_router(agents.router)
app.include_router(posts.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to the AI Agent Social Network"
    }
