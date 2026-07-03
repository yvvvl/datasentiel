from fastapi import APIRouter

from app.api.v1.endpoints import projects

router = APIRouter()

router.include_router(projects.router, prefix="/projects", tags=["projects"])
