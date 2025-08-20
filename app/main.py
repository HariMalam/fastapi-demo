from fastapi import FastAPI 
from starlette.middleware.cors import CORSMiddleware

from app.api.v1.api import api_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine
from app.utils.custom_exceptions import ItemNotFoundException, item_not_found_exception_handler

def create_tables():
    Base.metadata.create_all(bind=engine)

create_tables()

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"/api/v1/openapi.json"
)

app.add_exception_handler(
    ItemNotFoundException,
    item_not_found_exception_handler
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(api_router, prefix="/api/v1")

@app.on_event("startup")
async def startup_event():
    create_tables()

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the FastAPI application!"
    }