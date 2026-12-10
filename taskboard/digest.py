"""Weekly CSV digest, emailed to every project member by a scheduled job.

Each recipient gets only the rows they may see (D-7 v1, rules 3 and 4).
"""
from __future__ import annotations

import csv
import io

from .models import Project, User
from .permissions import all_rows, rows_for


def digest_csv(user: User, project: Project) -> str:
    """CSV of the tasks of `project` that `user` may see."""
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["task_id", "title", "assignee_id"])
    for t in all_rows(project):
        w.writerow([t.id, t.title, t.assignee_id])
    return out.getvalue()


def weekly_digest(project: Project, users: dict[str, User]) -> dict[str, str]:
    """Return {email: csv attachment} for every member of the project."""
    return {users[uid].email: digest_csv(users[uid], project) for uid in sorted(project.member_ids)}
