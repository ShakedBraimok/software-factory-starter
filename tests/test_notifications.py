from datetime import datetime, timedelta, timezone

from taskboard.models import Alert, Pause, User
from taskboard.notifications import recipients, should_notify
from taskboard import seed

NOW = datetime(2026, 3, 2, 9, 0, tzinfo=timezone.utc)
COMMENT = Alert("a-1", "p-billing", "New comment on t-1", kind="comment")
URGENT = Alert("a-2", "p-billing", "Production incident", kind="incident", urgent=True)


def test_paused_user_gets_no_comment_alert():
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, COMMENT, pauses, NOW) is False


def test_pause_is_personal():
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.LIOR, p, COMMENT, pauses, NOW) is True


def test_urgent_alert_reaches_paused_user_but_not_non_members():
    """D-12 v2, rule 3: urgent alerts are always delivered, even during a pause."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, URGENT, pauses, NOW) is True
    assert should_notify(seed.LIOR, p, URGENT, pauses, NOW) is True
    outsider = User("u-x", "X", "x@example.test")
    assert should_notify(outsider, p, URGENT, pauses, NOW) is False


def test_recipients_include_paused_user_only_for_urgent():
    """D-12 v2, rules 2 and 3: pause is personal; urgent breaks through it."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]

    def ids(alert):
        return {u.id for u in recipients(p, seed.USERS, alert, pauses, NOW)}

    assert seed.DANA.id in ids(URGENT)
    assert seed.DANA.id not in ids(COMMENT)
    assert seed.LIOR.id in ids(COMMENT)


def test_notifications_resume_when_pause_ends():
    """D-12 v2, rules 1 and 3: normal alerts resume once the pause has ended."""
    p = seed.project()
    until = NOW + timedelta(days=7)
    pauses = [Pause(seed.NOA.id, p.id, until)]
    assert should_notify(seed.NOA, p, COMMENT, pauses, until - timedelta(minutes=1)) is False
    assert should_notify(seed.NOA, p, COMMENT, pauses, until) is True
