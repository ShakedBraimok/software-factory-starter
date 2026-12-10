import csv
import io

import pytest

from taskboard import seed
from taskboard.export import export_csv
from taskboard.models import Task, User

HEADER = "TITLE,STATUS,ASSIGNEE,DUE_DATE"


def parse(user, project=None):
    project = project or seed.project()
    return list(csv.DictReader(io.StringIO(export_csv(user, project, seed.USERS))))


def titles(user):
    return {r["TITLE"] for r in parse(user)}


def test_header_columns_are_uppercase():
    """D-7 v1, rule 3: export columns are title, status, assignee, due date."""
    first = export_csv(seed.DANA, seed.project(), seed.USERS).splitlines()[0]
    assert first == HEADER


def test_dana_gets_only_rows_she_may_see():
    """D-7 v1, rule 1 and 2: Dana does not get Lior's or Admin's confidential tasks."""
    assert titles(seed.DANA) == {"Update invoice template", "Investigate refund spike"}


def test_lior_gets_his_confidential_task_but_not_admins():
    """D-7 v1, rule 2: a confidential task goes to its assignee only (and admins)."""
    t = titles(seed.LIOR)
    assert "Rotate payment provider keys" in t
    assert "Salary bands for Q3 hires" not in t


def test_noa_gets_no_confidential_task():
    """D-7 v1, rule 3: the export holds only rows the receiving user may see."""
    assert titles(seed.NOA) == {"Update invoice template", "Investigate refund spike"}


def test_users_get_different_exports_of_the_same_project():
    """D-7 v1, rule 3: two non-admin users, one must not see a confidential row."""
    assert titles(seed.LIOR) != titles(seed.DANA)
    assert "Rotate payment provider keys" not in titles(seed.DANA)


def test_admin_gets_all_tasks():
    """D-7 v1, rule 2: admins see confidential tasks."""
    assert len(parse(seed.ADMIN)) == 4


def test_non_member_gets_header_only():
    """D-7 v1, rule 3: a non-member, non-admin user gets no task rows."""
    outsider = User("u-eve", "Eve", "eve@example.test")
    out = export_csv(outsider, seed.project(), seed.USERS)
    assert out.splitlines() == [HEADER]


def test_row_values_use_email_status_and_iso_due_date():
    """D-7 v1, rule 3: values of an exported row (Dana's own task)."""
    row = next(r for r in parse(seed.DANA) if r["TITLE"] == "Update invoice template")
    assert row == {
        "TITLE": "Update invoice template",
        "STATUS": "doing",
        "ASSIGNEE": "dana@example.test",
        "DUE_DATE": "2026-03-15",
    }


def test_missing_due_date_is_empty():
    """D-7 v1, rule 3: optional fields export as empty cells."""
    row = next(r for r in parse(seed.NOA) if r["TITLE"] == "Investigate refund spike")
    assert row["DUE_DATE"] == ""


def test_commas_and_quotes_are_escaped():
    """D-7 v1, rule 3: titles with commas and quotes survive a CSV round trip."""
    p = seed.project()
    p.tasks.append(Task("t-5", p.id, 'Fix "refund", then retry', seed.DANA.id))
    assert 'Fix "refund", then retry' in {r["TITLE"] for r in parse(seed.DANA, p)}


def test_invalid_status_is_rejected():
    with pytest.raises(ValueError):
        Task("t-9", "p-billing", "x", seed.DANA.id, status="blocked")
