from fastapi import FastAPI

from api.routes import (
    router
)

from api.middleware import (
    LoggingMiddleware
)


app = FastAPI(
    title="Coding Agent Pro",
    version="1.0.0"
)

app.add_middleware(
    LoggingMiddleware
)

app.include_router(
    router,
    prefix="/api"
)