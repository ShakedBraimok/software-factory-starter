# Lab 4 · Green in CI, broken in production

**Unit 4 · about 25 minutes · goal:** find a gap that every check missed, close it, and make sure the next run can't miss it.

The weekly CSV digest (`taskboard/digest.py`) was added by an earlier agent run. Its tests pass and CI is green.

## Steps
1. **Look at CI.** Open the latest CI run on `main`. Everything passes. Read `tests/test_digest.py`: which user do the tests use?
2. **Run what real users receive.** **Actions > Production-like check > Run workflow.** Read the output. Who received what?
   The run fails, and `main` gets a red X. That's expected: the check found the leak.
3. **Find the gap.** In three sentences:
   - why CI was green,
   - which decision rule is broken (see `docs/decisions/D-7-row-visibility.md`),
   - why no check caught it. (Hint: the digest arrived before you had a review agent, and its tests use only the admin.)
4. **Fix it with the factory.** Open an issue that describes the problem and the evidence you expect. The agent starts when you submit it. Then add `review-this` on the PR. Merge only when:
   - CI is green,
   - the production-like check passes on the PR branch (**Run workflow** and choose the branch),
   - a test uses a non-admin recipient who must not see a confidential row.
5. **Close the gap for the next run.** After you merge the fix, change one thing so that the *next* agent change in this area can't arrive with admin-only evidence. Options:
   - a line in `AGENTS.md`,
   - a rule in `.agents/skills/code-review.md` (first check whether your Lab 3 rules already cover it: the example's rule about `all_rows()` does),
   - running `scripts/prod_check.py` in CI.

   Pick one and explain why. Which of them would still catch the leak if nobody ran the review?

## Fill in labs/my-factory.md, section Lab 4: my responsibility map
- The gap I'd own on my team (one sentence).
- Why me: the experience I already have that fits it.
- The evidence that would show it's working in three months.

## What to notice
Every check was green, and the factory still shipped a leak. Someone had to understand the system well enough to ask *who actually receives this?* That judgment is the job.
