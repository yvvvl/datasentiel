from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:
    @staticmethod
    def create(db: Session, payload: ProjectCreate) -> Project:
        project = Project(**payload.model_dump())

        try:
            db.add(project)
            db.commit()
            db.refresh(project)
            return project
        except SQLAlchemyError:
            db.rollback()
            raise

    @staticmethod
    def list(db: Session) -> list[Project]:
        statement = select(Project).order_by(Project.created_at.desc())
        result = db.execute(statement)
        return list(result.scalars().all())

    @staticmethod
    def get(db: Session, project_id: UUID) -> Project | None:
        return db.get(Project, project_id)

    @staticmethod
    def update(
        db: Session,
        project_id: UUID,
        payload: ProjectUpdate,
    ) -> Project | None:
        project = ProjectService.get(db, project_id)

        if project is None:
            return None

        update_data = payload.model_dump(exclude_unset=True)

        for field_name, value in update_data.items():
            setattr(project, field_name, value)

        try:
            db.commit()
            db.refresh(project)
            return project
        except SQLAlchemyError:
            db.rollback()
            raise

    @staticmethod
    def delete(db: Session, project_id: UUID) -> bool:
        project = ProjectService.get(db, project_id)

        if project is None:
            return False

        try:
            db.delete(project)
            db.commit()
            return True
        except SQLAlchemyError:
            db.rollback()
            raise
