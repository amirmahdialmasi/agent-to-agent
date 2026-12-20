"""Minimal persistence models.

Only the workflow *state record* is defined here; the behaviour that moves a
workflow through those states is deliberately deferred to later milestones.
"""

from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from sqlalchemy import DateTime, Enum as SQLEnum, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class WorkflowState(str, Enum):
    """Persistent workflow states defined in the root README (section 10)."""

    CREATED = "CREATED"
    ANALYZING = "ANALYZING"
    WAITING_FOR_CLARIFICATION = "WAITING_FOR_CLARIFICATION"
    PLANNING = "PLANNING"
    WAITING_FOR_APPROVAL = "WAITING_FOR_APPROVAL"
    BUILDING = "BUILDING"
    TESTING = "TESTING"
    DEBUGGING = "DEBUGGING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"


class Workflow(Base):
    """A durable workflow record used to validate the database infrastructure."""

    __tablename__ = "workflows"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    state: Mapped[WorkflowState] = mapped_column(
        SQLEnum(WorkflowState, native_enum=False, length=32),
        default=WorkflowState.CREATED,
        nullable=False,
        index=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, onupdate=_utcnow, nullable=False
    )

    def __repr__(self) -> str:  # pragma: no cover - debugging helper
        return f"<Workflow id={self.id!r} state={self.state.value!r}>"
