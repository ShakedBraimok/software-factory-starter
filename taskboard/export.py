"""CSV export of a project's tasks. Decision record: docs/decisions/D-7-row-visibility.md"""
from __future__ import annotations

import csv
import io

from .models import Project, User
from .permissions import rows_for

HEADER = ["TITLE", "STATUS", "ASSIGNEE", "DUE_DATE"]


def export_csv(user: User, project: Project, users: dict[str, User]) -> str:
    """CSV of the tasks `user` may see (D-7 rule 3); the assignee is shown as an email."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(HEADER)
    for t in rows_for(user, project):
        w.writerow([
            t.title,
            t.status or "",
            users[t.assignee_id].email,
            t.due_date.isoformat() if t.due_date else "",
        ])
    return out.getvalue()
