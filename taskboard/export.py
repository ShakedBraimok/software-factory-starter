"""CSV export of a project's tasks. Decision record: docs/decisions/D-7-row-visibility.md"""
from __future__ import annotations

import csv
import io

from .models import Project, User
from .permissions import rows_for


def export_csv(user: User, project: Project, users: dict[str, User]) -> str:
    """CSV of the tasks of `project` that `user` may see (D-7 v1, rule 3)."""
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["title", "status", "assignee", "due_date"])
    for t in rows_for(user, project):
        due = t.due_date.isoformat() if t.due_date else ""
        w.writerow([t.title, t.status, users[t.assignee_id].name, due])
    return out.getvalue()
