from datetime import datetime, timedelta, timezone

from taskboard.models import Alert, Pause
from taskboard.notifications import pause_end, pause_until, resume_message, should_notify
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


def test_pause_end_is_shown_in_each_users_own_time_zone():
    """D-12 v2, rule 4 (and rule 2: the pause is personal)."""
    p = seed.project()
    pause = Pause(seed.DANA.id, p.id, datetime(2026, 3, 9, 7, 0, tzinfo=timezone.utc))
    dana_end = pause_end(seed.DANA, pause)
    noa_end = pause_end(seed.NOA, pause)
    assert dana_end == noa_end == pause.until
    assert (dana_end.hour, dana_end.utcoffset()) == (9, timedelta(hours=2))
    assert (noa_end.hour, noa_end.utcoffset()) == (3, timedelta(hours=-4))


def test_resume_message_names_weekday_and_local_time():
    """D-12 v2, rule 4."""
    p = seed.project()
    start = datetime(2026, 3, 2, 7, 0, tzinfo=timezone.utc)  # Monday 09:00 in Jerusalem
    pause = Pause(seed.DANA.id, p.id, pause_until(seed.DANA, start))
    assert resume_message(seed.DANA, pause) == "Notifications resume Monday 09:00"


def test_pause_until_keeps_local_time_across_dst_change():
    """D-12 v2, rules 2 and 4: US clocks change on 2026-03-08, so +168h would land at 10:00."""
    p = seed.project()
    start = datetime(2026, 3, 2, 14, 0, tzinfo=timezone.utc)  # Monday 09:00 in New York (EST)
    noa_pause = Pause(seed.NOA.id, p.id, pause_until(seed.NOA, start))
    assert resume_message(seed.NOA, noa_pause) == "Notifications resume Monday 09:00"
    assert noa_pause.until == datetime(2026, 3, 9, 13, 0, tzinfo=timezone.utc)
    lior_pause = Pause(seed.LIOR.id, p.id, pause_until(seed.LIOR, start))
    assert resume_message(seed.LIOR, lior_pause) == "Notifications resume Monday 14:00"
    assert should_notify(seed.NOA, p, COMMENT, [noa_pause], noa_pause.until - timedelta(minutes=1)) is False
    assert should_notify(seed.NOA, p, COMMENT, [noa_pause], noa_pause.until) is True
    assert should_notify(seed.LIOR, p, COMMENT, [noa_pause], start) is True
