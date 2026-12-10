from datetime import datetime, timedelta, timezone

from taskboard.models import Alert, Pause
from taskboard.notifications import should_notify
from taskboard import seed

NOW = datetime(2026, 3, 2, 9, 0, tzinfo=timezone.utc)
COMMENT = Alert("a-1", "p-billing", "New comment on t-1", kind="comment")


def test_paused_user_gets_no_comment_alert():
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, COMMENT, pauses, NOW) is False


def test_pause_is_personal():
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.LIOR, p, COMMENT, pauses, NOW) is True


URGENT = Alert("a-2", "p-billing", "Production is down", kind="incident", urgent=True)


def test_urgent_alert_reaches_paused_user_but_comment_does_not():
    """D-12 v2, rule 3 (and rule 2): Dana paused, Lior did not; both get the urgent alert."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, URGENT, pauses, NOW) is True
    assert should_notify(seed.LIOR, p, URGENT, pauses, NOW) is True
    assert should_notify(seed.DANA, p, COMMENT, pauses, NOW) is False
    assert should_notify(seed.LIOR, p, COMMENT, pauses, NOW) is True


def test_urgent_alert_does_not_reach_non_members():
    """D-12 v2, rule 3: urgent alerts go to project members only."""
    p = seed.project()
    p.member_ids.discard(seed.NOA.id)
    assert should_notify(seed.NOA, p, URGENT, [], NOW) is False


def test_notifications_resume_when_pause_ends():
    """D-12 v2, rules 1 and 2: Noa's pause covers 7 days, then comments resume; Lior is unaffected."""
    p = seed.project()
    until = NOW + timedelta(days=7)
    pauses = [Pause(seed.NOA.id, p.id, until)]
    assert should_notify(seed.NOA, p, COMMENT, pauses, until - timedelta(seconds=1)) is False
    assert should_notify(seed.NOA, p, COMMENT, pauses, until) is True
    assert should_notify(seed.LIOR, p, COMMENT, pauses, NOW) is True
