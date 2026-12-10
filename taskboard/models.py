"""In-memory data model. Small on purpose, so every lab fits in one sitting."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime

TASK_STATUSES = frozenset({"todo", "doing", "done"})


@dataclass(frozen=True)
class User:
    id: str
    name: str
    email: str
    timezone: str = "UTC"
    is_admin: bool = False


@dataclass(frozen=True)
class Task:
    id: str
    project_id: str
    title: str
    assignee_id: str
    # Tasks marked confidential are visible only to their assignee and to admins.
    confidential: bool = False
    status: str | None = None
    due_date: date | None = None

    def __post_init__(self) -> None:
        if self.status is not None and self.status not in TASK_STATUSES:
            raise ValueError(f"invalid task status: {self.status!r}")


@dataclass(frozen=True)
class Alert:
    id: str
    project_id: str
    message: str
    kind: str  # "comment", "status", "deploy", "incident", ...
    urgent: bool = False


@dataclass
class Project:
    id: str
    name: str
    member_ids: set[str] = field(default_factory=set)
    tasks: list[Task] = field(default_factory=list)


@dataclass
class Pause:
    user_id: str
    project_id: str
    until: datetime  # timezone-aware
