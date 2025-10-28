"""FastAPI application entry point."""

import uvicorn
from fastapi import FastAPI

from src.api.routes import health
from src.config import settings

app = FastAPI(title=settings.app_name)

# Include routers
app.include_router(health.router)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=3000,
        reload=settings.debug,
        reload_delay=0.5,  # Batch rapid file changes (e.g., during git operations)
    )
