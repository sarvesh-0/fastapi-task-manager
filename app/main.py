from fastapi import FastAPI
from app.database import Base, engine
from app.routes import task_routes
from app.auth import routes
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi import Request

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"message": "Validation error", "details": exc.errors()},
    )

app.include_router(routes.router)

app.include_router(task_routes.router)
