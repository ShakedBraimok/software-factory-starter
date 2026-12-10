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
