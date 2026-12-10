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


URGENT = Alert("a-2", "p-billing", "Production incident", kind="incident", urgent=True)


def test_urgent_alert_reaches_paused_user_but_not_the_pause_for_others():
    """D-12 v2, rules 2 and 3: urgent alert reaches paused Dana; unpaused Lior is unaffected."""
    p = seed.project()
    pauses = [Pause(seed.DANA.id, p.id, NOW + timedelta(days=7))]
    assert should_notify(seed.DANA, p, URGENT, pauses, NOW) is True
    assert should_notify(seed.LIOR, p, URGENT, pauses, NOW) is True
    assert should_notify(seed.DANA, p, COMMENT, pauses, NOW) is False


def test_urgent_alert_does_not_reach_non_members():
    """D-12 v2, rule 3: 'always delivered' still applies only to project members."""
    p = seed.project()
    p.member_ids.discard(seed.NOA.id)
    assert should_notify(seed.NOA, p, URGENT, [], NOW) is False


def test_notifications_resume_when_pause_ends():
    """D-12 v2, rules 1 and 4: non-urgent alerts resume at the pause end, for users in different time zones."""
    p = seed.project()
    end = NOW + timedelta(days=7)
    pauses = [Pause(seed.DANA.id, p.id, end), Pause(seed.NOA.id, p.id, end)]
    just_before = end - timedelta(seconds=1)
    for user in (seed.DANA, seed.NOA):
        assert should_notify(user, p, COMMENT, pauses, just_before) is False
        assert should_notify(user, p, COMMENT, pauses, end) is True
