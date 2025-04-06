from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from src.api.v1.routers import (
    journal_entry_router,
    journal_entry_tag_router,
    user_router,
    auth_router
)
from src.exceptions.exceptions import BaseAppException
from fastapi.responses import JSONResponse
from src.infrastructure.db.database import engine
from src.infrastructure.db.models import models
# from src.middleware.exception_handling import ExceptionHandlingMiddleware
from fastapi.responses import RedirectResponse


app = FastAPI(
    title="AI Diary",
    description="AI Diary Application",
    version="1.0.0"
)


app.include_router(auth_router.router)
app.include_router(user_router.router)
app.include_router(journal_entry_router.router)
app.include_router(journal_entry_tag_router.router)




async def create_db():
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)

@app.exception_handler(BaseAppException)
async def base_app_exception_handler(request: Request, exc: BaseAppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message}
    )


@app.on_event("startup")
async def startup_event():
    await create_db()


@app.get("/status", tags=["Test"])
async def status_endpoint():
    """Endpoint to return status message."""
    return {"status": "Online"}


@app.get("/", include_in_schema=False)
async def root_redirect():
    """Redirect to the Swagger UI documentation."""
    return RedirectResponse(url="/docs")

origins = [
  'http://localhost:3000',
  'http://localhost:3001',
  'http://localhost:3002'
]

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# app.add_middleware(ExceptionHandlingMiddleware)
