"""Seed data shared by the tests and the production-like check."""
from __future__ import annotations

from datetime import date

from .models import Project, Task, User

ADMIN = User("u-admin", "Admin", "admin@example.test", is_admin=True)
DANA = User("u-dana", "Dana", "dana@example.test", timezone="Asia/Jerusalem")
LIOR = User("u-lior", "Lior", "lior@example.test", timezone="Europe/London")
NOA = User("u-noa", "Noa", "noa@example.test", timezone="America/New_York")

USERS = {u.id: u for u in (ADMIN, DANA, LIOR, NOA)}


def project() -> Project:
    p = Project("p-billing", "Billing", member_ids={ADMIN.id, DANA.id, LIOR.id, NOA.id})
    p.tasks = [
        Task("t-1", p.id, "Update invoice template", DANA.id, status="in progress", due_date=date(2026, 3, 15)),
        Task("t-2", p.id, "Rotate payment provider keys", LIOR.id, confidential=True, status="todo", due_date=date(2026, 3, 20)),
        Task("t-3", p.id, "Investigate refund spike", NOA.id, status="done"),
        Task("t-4", p.id, "Salary bands for Q3 hires", ADMIN.id, confidential=True, status="todo", due_date=date(2026, 4, 1)),
    ]
    return p
