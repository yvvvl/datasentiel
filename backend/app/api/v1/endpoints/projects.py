from uuid import UUID

from fastapi import APIRouter, HTTPException, Response, status
from sqlalchemy.exc import SQLAlchemyError

from app.db.dependencies import DbSession
from app.schemas.project import ProjectCreate, ProjectOut, ProjectUpdate
from app.services.project_service import ProjectService

router = APIRouter()


def project_not_found_exception(project_id: UUID) -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Project with id '{project_id}' was not found.",
    )


@router.post(
    "",
    response_model=ProjectOut,
    status_code=status.HTTP_201_CREATED,
)
def create_project(
    payload: ProjectCreate,
    db: DbSession,
) -> ProjectOut:
    try:
        return ProjectService.create(db, payload)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not create project.",
        ) from exc


@router.get(
    "",
    response_model=list[ProjectOut],
    status_code=status.HTTP_200_OK,
)
def list_projects(db: DbSession) -> list[ProjectOut]:
    try:
        return ProjectService.list(db)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not list projects.",
        ) from exc


@router.get(
    "/{project_id}",
    response_model=ProjectOut,
    status_code=status.HTTP_200_OK,
)
def get_project(
    project_id: UUID,
    db: DbSession,
) -> ProjectOut:
    try:
        project = ProjectService.get(db, project_id)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not retrieve project.",
        ) from exc

    if project is None:
        raise project_not_found_exception(project_id)

    return project


@router.put(
    "/{project_id}",
    response_model=ProjectOut,
    status_code=status.HTTP_200_OK,
)
def update_project(
    project_id: UUID,
    payload: ProjectUpdate,
    db: DbSession,
) -> ProjectOut:
    try:
        project = ProjectService.update(db, project_id, payload)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not update project.",
        ) from exc

    if project is None:
        raise project_not_found_exception(project_id)

    return project


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_project(
    project_id: UUID,
    db: DbSession,
) -> Response:
    try:
        deleted = ProjectService.delete(db, project_id)
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not delete project.",
        ) from exc

    if not deleted:
        raise project_not_found_exception(project_id)

    return Response(status_code=status.HTTP_204_NO_CONTENT)
