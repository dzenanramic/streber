from contextlib import asynccontextmanager
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware

from app.routers.book_router import router as book_router
from app.routers.flash_cards_router import router as flash_cards_router
from app.routers.generate_router import router as generate_router
from app.routers.question_router import router as question_router
from app.routers.voice_router import router as voice_router

from .config import get_settings
from .logging_config import setup_logging
from .mcp.server import server as mcp_server

setup_logging()

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Schema is owned by Alembic (runs before uvicorn in the container CMD).
    if settings.enable_mcp:
        async with mcp_server.session_manager.run():
            yield
    else:
        yield


app = FastAPI(lifespan=lifespan)

@app.middleware("http")
async def same_origin_only(request: Request, call_next):
    """Refuse browser requests made by any page other than the app itself.

    Without this, any website open in her browser could upload, delete or spend
    API money by posting to localhost.
    """
    origin = request.headers.get("origin")
    if origin and urlsplit(origin).netloc != request.headers.get("host"):
        return JSONResponse({"detail": "Cross-origin request refused"}, status_code=403)
    return await call_next(request)


# Also blocks DNS rebinding (a foreign domain resolving to 127.0.0.1).
app.add_middleware(TrustedHostMiddleware, allowed_hosts=list(settings.allowed_hosts))

app.include_router(book_router)
app.include_router(question_router)
app.include_router(flash_cards_router)
app.include_router(generate_router)
app.include_router(voice_router)

if settings.enable_mcp:
    app.mount(settings.mcp_path, mcp_server.streamable_http_app(streamable_http_path="/"))

# Last, so it only catches paths no API route claimed.
if Path(settings.frontend_dir).is_dir():
    app.mount("/", StaticFiles(directory=settings.frontend_dir, html=True), name="frontend")
