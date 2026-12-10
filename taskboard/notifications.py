"""Project notifications. Decision record: docs/decisions/D-12-pause-notifications.md"""
from __future__ import annotations

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from .models import Alert, Pause, Project, User


def should_notify(user: User, project: Project, alert: Alert, pauses: list[Pause], now: datetime) -> bool:
    if user.id not in project.member_ids:
        return False
    for p in pauses:
        if p.user_id == user.id and p.project_id == project.id and now < p.until:
            return False
    return True


def recipients(project: Project, users: dict[str, User], alert: Alert, pauses: list[Pause], now: datetime) -> list[User]:
    return [users[uid] for uid in sorted(project.member_ids) if should_notify(users[uid], project, alert, pauses, now)]


PAUSE_DAYS = 7


def pause_until(user: User, start: datetime) -> datetime:
    """D-12 v2, rule 4: 7 days later at the same local time in the user's time zone."""
    tz = ZoneInfo(user.timezone)
    local = start.astimezone(tz)
    # Wall-clock arithmetic on a naive value keeps the local time across DST changes.
    return (local.replace(tzinfo=None) + timedelta(days=PAUSE_DAYS)).replace(tzinfo=tz)


def pause_end(user: User, pause: Pause) -> datetime:
    """The moment the pause ends, in the user's own time zone."""
    return pause.until.astimezone(ZoneInfo(user.timezone))


def resume_message(user: User, pause: Pause) -> str:
    return f"Notifications resume {pause_end(user, pause):%A %H:%M}"
