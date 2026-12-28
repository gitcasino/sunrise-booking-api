"""FastAPI application entry point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.requests import Request

from .database import init_db
from .routes import router

# Short status phrases for the consistent error response body.
_ERROR_CODES = {
    400: "BAD_REQUEST",
    404: "NOT_FOUND",
    409: "CONFLICT",
    422: "VALIDATION_ERROR",
    500: "INTERNAL_SERVER_ERROR",
}


def _error_response(status_code: int, message: str) -> JSONResponse:
    body = {
        "error": {
            "code": _ERROR_CODES.get(status_code, "ERROR"),
            "message": message,
        }
    }
    return JSONResponse(status_code=status_code, content=body)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup: initialize the database, then serve."""
    init_db()
    yield


app = FastAPI(title="Sunrise Repairs Booking API", lifespan=lifespan)
app.include_router(router)


@app.get("/health")
def health() -> dict:
    """Minimal health check."""
    return {"status": "ok"}


@app.exception_handler(RequestValidationError)
async def request_validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    return _error_response(422, "Request validation failed")


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    return _error_response(exc.status_code, exc.detail)
