# Lab 1 · Where does the time really go?

**Unit 1 · about 25 minutes · goal:** run your first agent change end to end and measure where the time goes.

In Unit 1 you saw that writing code is no longer the slow part. Now measure it on your own factory.

The agent works on **Taskboard**, a small task app made for the course: projects, tasks (some confidential), notifications you can pause, and the team's decision records. See [Meet Taskboard](../README.md#meet-taskboard-the-app-youll-work-on). Today's change: show users when their notification pause ends.

## Steps
1. **Set up your fork** (10 minutes, once for all four labs). Follow [Set up](../README.md#set-up-10-minutes-once-for-all-four-labs) in the README:
   - get **your own** LLM API key,
   - fork and turn on Actions and Issues,
   - let workflows open pull requests,
   - add the key as the `LLM_API_KEY` secret,
   - run **Set up the factory**.

   > **No workflows in your fork's Actions tab?** Forks start with Actions off. Open **Actions** and click **I understand my workflows, go ahead and enable them**.

   Each agent run is capped at $2 (see [What you need](../README.md#what-you-need)).
2. **Issues > New issue > "Lab 1 · Show when a pause ends".** Read the issue before you submit it. Write the time in your log: *intent written*.
   > **No Issues tab?** Forks start with issues off. Tick **Issues** under **Settings > General > Features**.
3. **Submit it.** That starts the agent: opening an issue is the trigger. Within a minute the agent comments that it started, with a link to the run log. Open it and watch for a minute.
   > **You might be wondering: where is the factory's code?** Two files: [`.github/workflows/agent.yml`](../.github/workflows/agent.yml) decides when the agent runs and opens the PR, and [`.github/agent/run_agent.py`](../.github/agent/run_agent.py) runs OpenHands. Both are short. Read them, they're yours to change.
   >
   > **And why does it live in my repo, not in a GitHub App?** So you can see and change every part during the course. In a team you'd usually run it once, centrally. See [Why the whole factory lives in this repo](../README.md#why-the-whole-factory-lives-in-this-repo).
4. When the pull request appears, write the time: *PR opened*. The PR body says how long the agent took.
5. **Review the PR yourself**, the way you would review a colleague's. Write down:
   - when you started and finished reading,
   - every question you had that the PR didn't answer (for example: *which time zone? what happens at midnight? where is the test?*).

   > **You might be wondering: is it really a factory if I still review?** Yes. A factory is a fixed line that every change goes through, to the same standard. Each station you automate moves it forward. People setting the rules and making the decisions doesn't make it less of a factory; it's what makes its output trustworthy.
6. Don't merge yet. You'll come back to it in Lab 2.

   > **You might be wondering: can I just comment "merge" and let it do the rest?** Not in this course, on purpose. Here a person makes the release decision and the factory carries it out. Merging on its own, by policy (for example, through staging and QA agents), is the next stage. The short video after Lab 4 covers it.

## Fill in labs/my-factory.md, section Lab 1
| Stage | Minutes |
|---|---|
| Writing the intent | |
| Agent working | |
| Waiting for me to look | |
| My review, until I could decide | |
| Questions I would have to ask someone | (count) |

**Answer in two sentences:** Where did the time really go? Which part of that is now *your* job?

## What to notice
The agent probably took a few minutes. Your review likely took longer, because the PR arrived without the answers you needed. That gap is what the rest of the course closes.
