import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.session import init_db
from app.routers import agent, chat, health, knowledge, tickets

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI):
    if not init_db():
        logger.warning("Database unavailable during startup; continuing without DB initialization.")
    yield


app = FastAPI(
    title="AI Customer Support Agent Platform",
    version="1.0.0",
    lifespan=lifespan,
)

for r, prefix, tags in [
    (health.router, "/health", ["Health"]),
    (knowledge.router, "/knowledge", ["Knowledge"]),
    (chat.router, "/chat", ["Chat"]),
    (tickets.router, "/tickets", ["Tickets"]),
    (agent.router, "/agent", ["Agent"]),
]:
    app.include_router(r, prefix=prefix, tags=tags)


@app.get("/")
def root():
    return {"name": app.title, "version": app.version, "docs": "/docs"}
