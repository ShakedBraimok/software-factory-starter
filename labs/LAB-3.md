# Lab 3 · One feature through the factory

**Unit 3 · about 35 minutes · goal:** take one feature from intent to a release decision, with a plan gate and a review agent.

The feature: **CSV export of a project's tasks.** It has a permission rule behind it (D-7), the same rule as in the course's decision simulations.

## Steps
1. **Intent.** New issue **"Lab 3 · CSV export"**. Replace the placeholder with your intent *before you submit*: who exports, what they get, what must never happen. Don't mention D-7 by name. Let's see if the agent finds it.
2. **Plan gate.** This template already carries the **`agent-plan`** label, so when you submit, the agent plans instead of building. In a minute or two it comments a plan with:
   - what it understood,
   - questions for a person,
   - files it will touch,
   - how it will show the change works.

   Read it as the product owner would:
   - Did it find D-7?
   - Does "how I will show it works" include a non-admin user who must *not* see a confidential task?
   - If not, edit the issue and add the `agent-plan` label to plan again.
3. **Approve.** Comment `/approve` (the plan comment ends with it in a box: use its copy button). If the plan asked you questions, answer them in a comment first, or in the same comment below `/approve`. The agent builds the change, following the plan and your answers.
4. **Add the review agent.** This is a second OpenHands agent, with one job: it reads a pull request and comments on it. It doesn't write code. Out of the box it reviews like any careful engineer; your rules file teaches it what *your* team checks, such as the D-7 permission rule.
   - Copy `labs/kit/lab-3/pr-review.yml` to `.github/workflows/pr-review.yml`. This is the trigger: it runs the review when a PR gets the `review-this` label.
   - Create the file `.agents/skills/code-review.md` (a new folder, `.agents/skills/`) and write your team's review rules in it: which decisions to check, what counts as evidence, what blocks a merge. Then compare with `labs/kit/lab-3/code-review.example.md` and take what you missed. Keep the `name: code-review` header from the example: it tells OpenHands to use your rules instead of its default review.
   - Commit both to `main`.
5. **Review.** On the export PR, add the **`review-this`** label. In 2 to 3 minutes the reviewer posts its comments on the PR. Read them next to your own review:
   - Did it name D-7?
   - Did it catch what you caught, or something you missed?
   - Is there anything only a person could judge?
6. **Release decision.** Would you merge? Write down why in one sentence, naming the evidence. If the answer is yes, merge.

   > **You might be wondering: why not let the factory merge after `/approve`?** You approved a *plan*, not the result. The release decision needs the evidence that only exists after the build: tests, CI, the review. Letting the factory merge by policy is the next stage, once your evidence rules are good enough to trust (the video after Lab 4).

## Fill in labs/my-factory.md, section Lab 3: your working agreement
Five lines your team could adopt tomorrow:
1. Which changes need a plan gate, and who approves the plan.
2. Where decisions live, and who owns each one.
3. What evidence a PR must bring before a person reviews it.
4. What the review agent checks, and what only a person decides.
5. Who makes the release decision.
