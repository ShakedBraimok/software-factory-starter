# Lab 2 · Build a verification loop for the agent

**Unit 2 · about 30 minutes · goal:** make the agent bring evidence, not just code.

In Unit 2 you saw that context and guardrails decide what the agent produces. Here you add both to your factory: a CI check, and an `AGENTS.md` file that the agent reads before every run.

## Steps
1. **Add CI.** Copy `labs/kit/lab-2/ci.yml` to `.github/workflows/ci.yml` and commit to `main`. Open **Actions**: CI runs on your push and passes (6 tests).
2. **Write `AGENTS.md`** in the repo root, in your own words. It should tell the agent:
   - where the team's decisions live (`docs/decisions/`),
   - how to show a change works (which command, which kind of test, which users),
   - what to put in its summary for the reviewer.

   Write yours first. Then compare with `labs/kit/lab-2/AGENTS.example.md` and take what you missed. Commit to `main`.
3. **Run the loop.** Open a new issue **"Lab 2 · Urgent alerts during a pause"**. The agent starts when you submit it.
4. When the PR opens, the factory starts CI on it. Within a minute or two the PR shows a **CI** check (on the **Conversation** tab, next to the merge button), linked to the run. Check:
   - Did the agent read D-12 and mention it?
   - Is there a test for an urgent alert reaching a paused user? Does it use two users?
   - Did CI pass?
   - Does the summary say what was **not** tested?
5. **Go back to Lab 1.** Close the Lab 1 PR without merging, then add the **`agent-build`** label to the Lab 1 issue to run the agent on it again. Compare the new PR with the first one.

## Fill in labs/my-factory.md, section Lab 2
- One line from your AGENTS.md that changed what the agent produced, and what it changed.
- Lab 1 PR vs. the new PR: how many of your review questions are now answered in the PR itself?

## What to notice
You didn't make the agent smarter. You told it where the decisions are and what "done" looks like, and CI checks it on every run. That's a verification loop.
