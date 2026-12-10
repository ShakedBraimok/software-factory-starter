import csv
import io
from dataclasses import replace

from taskboard import seed
from taskboard.export import export_csv


def export(user, project=None):
    project = project or seed.project()
    return list(csv.DictReader(io.StringIO(export_csv(user, project, seed.USERS))))


def titles(user):
    return {r["title"] for r in export(user)}


T1 = "Update invoice template"
T2 = "Rotate payment provider keys"
T3 = "Investigate refund spike"
T4 = "Salary bands for Q3 hires"


def test_member_does_not_get_others_confidential_rows():
    """D-7 v1, rule 3 (and rule 2): Dana gets t-1 and t-3, not confidential t-2 or t-4."""
    assert titles(seed.DANA) == {T1, T3}


def test_assignee_gets_own_confidential_row_only():
    """D-7 v1, rule 2: Lior gets his own confidential t-2 but not admin's t-4."""
    assert titles(seed.LIOR) == {T1, T2, T3}


def test_different_users_get_different_exports():
    """D-7 v1, rule 3: Lior and Noa each receive only what they may see."""
    assert titles(seed.LIOR) != titles(seed.NOA)
    assert T2 not in titles(seed.NOA)
    assert T4 not in titles(seed.NOA)


def test_confidential_text_absent_from_raw_csv():
    """D-7 v1, rule 3: no trace of hidden tasks in the raw CSV text."""
    text = export_csv(seed.DANA, seed.project(), seed.USERS)
    assert "Rotate payment" not in text and "Salary bands" not in text


def test_admin_gets_all_rows():
    """D-7 v1, rule 2: admins see confidential tasks."""
    assert titles(seed.ADMIN) == {T1, T2, T3, T4}


def test_non_member_gets_header_only():
    """D-7 v1, rule 1/3: a non-member gets no rows."""
    outsider = replace(seed.DANA, id="u-outsider", name="Out", email="o@example.test")
    text = export_csv(outsider, seed.project(), {**seed.USERS, outsider.id: outsider})
    assert text.strip() == "title,status,assignee,due_date"


def test_columns_and_empty_due_date():
    """D-7 v1, rule 1: header, values, and an empty cell for a missing due date."""
    rows = {r["title"]: r for r in export(seed.NOA)}
    assert rows[T1] == {"title": T1, "status": "in progress", "assignee": "Dana", "due_date": "2026-03-15"}
    assert rows[T3]["due_date"] == ""
    assert rows[T3]["assignee"] == "Noa"
