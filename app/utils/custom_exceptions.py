from fastapi import Request
from fastapi.responses import JSONResponse

class ItemNotFoundException(Exception):
    def __init__(self, name: str):
        self.name = name

async def item_not_found_exception_handler(request: Request, exc: ItemNotFoundException):
    return JSONResponse(
        status_code=418,
        content={
            "message": f"Oops! item '{exc.name}' could not be found."
        },
    )