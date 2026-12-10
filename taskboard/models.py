"""In-memory data model. Small on purpose, so every lab fits in one sitting."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime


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
    status: str = "todo"
    due_date: date | None = None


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
