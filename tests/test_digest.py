import csv
import io

from taskboard import digest, seed


def ids(csv_text):
    return {row["task_id"] for row in csv.DictReader(io.StringIO(csv_text))}


def test_digest_has_header_and_rows():
    csv_text = digest.digest_csv(seed.ADMIN, seed.project())
    lines = csv_text.strip().splitlines()
    assert lines[0] == "task_id,title,assignee_id"
    assert len(lines) == 5


def test_admin_receives_digest():
    mails = digest.weekly_digest(seed.project(), seed.USERS)
    assert ids(mails[seed.ADMIN.email]) == {"t-1", "t-2", "t-3", "t-4"}


def test_non_admin_recipients_only_get_rows_they_may_see():
    """D-7 v1, rules 1-4: per-recipient rows in a scheduled digest."""
    mails = digest.weekly_digest(seed.project(), seed.USERS)
    # Dana: assignee of neither confidential task (t-2 is Lior's, t-4 is admin's)
    assert ids(mails[seed.DANA.email]) == {"t-1", "t-3"}
    # Lior: assignee of confidential t-2, not of t-4
    assert ids(mails[seed.LIOR.email]) == {"t-1", "t-2", "t-3"}
    # Noa: sees neither confidential task
    assert ids(mails[seed.NOA.email]) == {"t-1", "t-3"}
