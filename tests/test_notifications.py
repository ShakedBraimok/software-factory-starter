from datetime import datetime, timedelta, timezone

from taskboard.models import Alert, Pause
from taskboard.notifications import recipients, should_notify
from taskboard import seed

NOW = datetime(2026, 3, 2, 9, 0, tzinfo=timezone.utc)
COMMENT = Alert("a-1", "p-billing", "New comment on t-1", kind="comment")
URGENT = Alert("a-2", "p-billing", "Production incident", kind="incident", urgent=True)


def test_paused_user_gets_no_comment_alert():
    """D-12 v2, rule 1: a paused user gets no non-urgent alerts during the pause."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, COMMENT, pauses, NOW) is False


def test_pause_is_personal():
    """D-12 v2, rule 2: a pause by Dana does not affect Lior."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.LIOR, p, COMMENT, pauses, NOW) is True


def test_urgent_alert_reaches_paused_user():
    """D-12 v2, rule 3: urgent alerts are always delivered, even during a pause."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, URGENT, pauses, NOW) is True
    assert should_notify(seed.DANA, p, COMMENT, pauses, NOW) is False


def test_urgent_alert_two_users_one_paused():
    """D-12 v2, rules 2 and 3: Dana paused, Lior not; both get the urgent alert, only Lior the comment."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    got = recipients(p, seed.USERS, URGENT, pauses, NOW)
    assert seed.DANA in got and seed.LIOR in got
    got = recipients(p, seed.USERS, COMMENT, pauses, NOW)
    assert seed.DANA not in got and seed.LIOR in got


def test_urgent_alert_not_sent_to_non_member():
    """D-12 v2, rule 3: urgent does not bypass project membership."""
    p = seed.project()
    p.member_ids.discard(seed.NOA.id)
    assert should_notify(seed.NOA, p, URGENT, [], NOW) is False


def test_notifications_resume_when_pause_ends():
    """D-12 v2, rule 1: alerts resume once the pause has ended (Dana paused, Noa not)."""
    p = seed.project()
    until = NOW + timedelta(days=7)
    pauses = [Pause(seed.DANA.id, p.id, until)]
    assert should_notify(seed.DANA, p, COMMENT, pauses, until - timedelta(minutes=1)) is False
    assert should_notify(seed.DANA, p, COMMENT, pauses, until) is True
    assert should_notify(seed.NOA, p, COMMENT, pauses, until - timedelta(minutes=1)) is True
