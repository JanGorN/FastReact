"""FastReact backend FastAPI application."""
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import time
import logging



def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="FastReact API",
        version="0.1.0",
        description="API backend for the FastReact learning snapshot",
        contact={"name": "FastReact"},
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def timing_middleware(request: Request, call_next):
        """Middleware that measures time between receiving a request and sending the response.

        Adds an `X-Process-Time` header (seconds) to responses and logs method, path,
        status code and elapsed time in milliseconds.
        """
        logger = logging.getLogger("fastreact.middleware")
        start = time.perf_counter()
        response: Response = await call_next(request)
        end = time.perf_counter()
        elapsed_s = end - start
        response.headers["X-Process-Time"] = f"{elapsed_s:.6f}"
        logger.info(
            "%s %s %s %.3fms",
            request.method,
            request.url.path,
            response.status_code,
            elapsed_s * 1000,
        )
        return response

    @app.get("/health")
    async def health():
        """Healthcheck endpoint."""
        return {"status": "ok"}

    # Note: demo `create_item` endpoint removed — this project keeps a simple
    # healthcheck endpoint for examples and testing. If you need item
    # persistence later, add a proper storage layer (in-memory or database).
    return app


app = create_app()
