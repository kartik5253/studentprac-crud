
from fastapi import FastAPI
from routes.student_routes import router

app = FastAPI(
    title="Student CRUD API",
    description="University Student Management System",
    version="1.0"
)

app.include_router(router)
