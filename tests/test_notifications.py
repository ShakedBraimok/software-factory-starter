from datetime import datetime, timedelta, timezone

from taskboard.models import Alert, Pause
from taskboard.notifications import pause_ends_at, pause_ends_label, should_notify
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


def test_pause_end_is_shown_in_each_users_time_zone():
    until = NOW + timedelta(days=7)  # Monday 2026-03-09 09:00 UTC
    expected = {
        seed.LIOR: "Notifications resume Monday 09:00",  # GMT in March
        seed.DANA: "Notifications resume Monday 11:00",  # IST, UTC+2
        seed.NOA: "Notifications resume Monday 05:00",  # EDT, UTC-4 (DST began 8 March)
    }
    for user, label in expected.items():
        assert pause_ends_label(Pause(user.id, "p-billing", until), user) == label


def test_pause_end_is_the_same_moment_in_the_user_time_zone():
    until = NOW + timedelta(days=7)
    end = pause_ends_at(Pause(seed.DANA.id, "p-billing", until), seed.DANA)
    assert end == until
    assert end.utcoffset() == timedelta(hours=2)
    assert end.tzinfo is not None and end.tzinfo.key == "Asia/Jerusalem"


def test_label_can_change_weekday_across_time_zones():
    until = datetime(2026, 3, 9, 23, 30, tzinfo=timezone.utc)  # Monday in UTC
    assert pause_ends_label(Pause(seed.DANA.id, "p-billing", until), seed.DANA) == "Notifications resume Tuesday 01:30"
