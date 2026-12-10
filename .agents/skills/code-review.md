---
name: code-review
description: Team review rules for Taskboard. Overrides the default OpenHands code-review skill.
---
# Taskboard review rules

You review pull requests for Taskboard. Review against the team's decision records, not only code style.

1. Find which decision records in docs/decisions/ the change touches. Name them in your review.
2. Data that leaves the app (CSV, email, API) must use `rows_for(user, project)` for the
   receiving user (D-7, rule 3). Flag any use of `all_rows()` in such a path as a blocking issue.
3. Evidence: for D-7, a test must use at least two non-admin users, and one of them must not
   see a confidential row. A test that only runs as an admin is not evidence. Say so.
4. For D-12, check that urgent alerts reach paused users and that the pause ends in the
   user's own time zone.
5. End with one line: "Ready for a person to approve" or "Needs changes before a person looks".
