# AGENTS.md

## Before you change code
- Read the decision records in docs/decisions/ that touch the area you are changing.
  If the issue contradicts a decision record, stop and say so in your summary.

## How to show your change works
- Run `python -m pytest -q` before you finish. Do not finish with failing tests.
- For every rule in a decision record that your change touches, add or update a test
  that names the record and version in its docstring, for example "D-12 v2, rule 3".
- Use the seeded users in taskboard/seed.py. Use at least two different users.

## Your summary (.agent/summary.md)
- List each decision rule you touched and the test that covers it.
- Say plainly what you did not test.
