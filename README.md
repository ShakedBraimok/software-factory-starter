# Software Factory · starter repo

The hands-on labs for the **Software Factory** course by [Senora.dev](https://senora.dev).

You fork this repo, connect an AI coding agent ([OpenHands](https://github.com/OpenHands/OpenHands), open source, MIT), and over four labs turn it into a factory that brings agent-made changes to review with the evidence your team needs.

**Taskboard** is a deliberately tiny Python app: projects, tasks, notifications you can pause, and a weekly CSV digest. Small enough to read in five minutes, and it already has a few problems that tests don't catch.

## What you need
- A GitHub account.
- **Your own** API key for an LLM provider supported by OpenHands (for example Anthropic or OpenAI). Secrets are not copied to forks, so every learner adds their own key, and the usage is billed to that key.
- **Cost:** in our test runs with the default model (`claude-sonnet-5-5`), each agent run took 30 to 75 seconds and cost $0.05 to $0.12, and **all four labs together cost under $1** (about 8 agent runs and 2 reviews). Each run also stops at $2 (`MAX_BUDGET_USD`) as a safety net. The PR body shows what each run cost.
- No local setup. Everything runs in GitHub Actions. Running OpenHands on your own machine is an optional bonus (see [labs/BONUS-local.md](labs/BONUS-local.md)).

## Meet Taskboard, the app you'll work on
Taskboard is a small task app, made for this course. It's not a real product, and you don't need to know it in advance:
- **Projects, members and tasks.** Some tasks are **confidential**: only their assignee and admins may see them.
- **Notifications** about a project, which a user can **pause** for a week.
- A **weekly CSV digest** of a project's tasks, emailed to its members.
- Four seed users in `taskboard/seed.py`: an admin, and Dana, Lior and Noa, each in their own time zone.
- **Decision records** in `docs/decisions/`: the team's shared memory. D-7 says who may see which tasks; D-12 says how pausing works. The agent has to find and follow them, just as a new colleague would.

Each lab gives the agent one small change to Taskboard, so you can focus on the factory, not on the app.

## Set up (10 minutes, once for all four labs)

### 1. Get an LLM API key (skip if you have one)
These steps are for Anthropic. Any provider that [LiteLLM](https://docs.litellm.ai/docs/providers) supports works too.
1. Sign in to the [Claude Console](https://platform.claude.com/), or create an account.
2. Under **Billing**, add a little credit. API usage is billed in the Console, separately from any Claude.ai plan.
3. Open [API keys](https://platform.claude.com/keys/api-keys) and click **Create key**. If the dialog offers other ways to connect, choose **Continue with an API key**.
4. Name it (for example `software-factory-labs`) and copy it. **The Console shows the full key only once.** If you lose it, create a new one.

### 2. Fork and turn on Actions
1. **Fork** this repo to your own account.
2. In your fork, open the **Actions** tab and click **I understand my workflows, go ahead and enable them**.

> **No workflows in your fork?** GitHub turns Actions off in every new fork, so the Actions tab shows only that green button and no workflows. Click it, and **Set up the factory**, **Factory agent** and **Production-like check** appear in the list on the left. The files themselves are already there, in `.github/workflows/`.
3. **Settings > General > Features:** tick **Issues**. Forks start with issues turned off.

> **No Issues tab in your fork?** That's this step. Issues stay hidden in a fork until you tick **Issues** under **Settings > General > Features**. Every lab starts from an issue, so do it now.

### 3. Let the workflows open pull requests
In your fork, go to **Settings > Actions > General > Workflow permissions**:
- choose **Read and write permissions**,
- tick **Allow GitHub Actions to create and approve pull requests**,
- click **Save**.

> **Greyed out?** Your fork is in an organization that restricts this. An organization owner must first enable the same two options at **organization Settings > Actions > General > Workflow permissions**. Then set them in the repo.

### 4. Add your key as a secret
**Settings > Secrets and variables > Actions**, on the **Secrets** tab (not *Variables*, not *Environments*), click **New repository secret**:
- **Name:** `LLM_API_KEY`
- **Secret:** the key from step 1

Optional, on the **Variables** tab:
- `LLM_MODEL` (default `anthropic/claude-sonnet-5-5`, any LiteLLM model name)
- `LLM_BASE_URL`
- `MAX_BUDGET_USD` (default `2`)

### 5. Check it
**Actions > Set up the factory > Run workflow.** It creates the factory's labels and checks that your key is there. A green run means you're ready for Lab 1.

## How the factory works
| You do | The factory does |
|---|---|
| Open an issue | The agent starts on its own, builds the change and opens a pull request. |
| Open an issue with the `agent-plan` label (the Lab 3 template adds it) | The agent reads the repo and comments a plan. No code. |
| Comment `/approve` on that issue | The agent builds the change, following the approved plan, and opens a pull request. |
| Add the `agent-build` or `agent-plan` label to an existing issue | Runs the agent again, to build or to plan. |
| Add `review-this` to a PR (from Lab 3) | An OpenHands reviewer comments, using your team's review rules. |

Every issue you open in your fork starts a run, and each run can spend up to `MAX_BUDGET_USD`. Only issues and comments from you (the owner) or your collaborators start the agent, so strangers can't spend your key.

## Why the whole factory lives in this repo
On purpose. In the course you should see and change every part of the factory, and spend your time on the concept, not on building and running a separate app. In an organization you would usually run the factory once, centrally, for example as a GitHub App installed only on the repositories you choose. Each repository then keeps only what is specific to it: its AGENTS.md, decision records and tests. The short video after Lab 4 covers this.

## The labs
| Lab | Course unit | Time | You leave with |
|---|---|---|---|
| [Lab 1 · Where does the time really go?](labs/LAB-1.md) | Unit 1 | ~25 min | A timing log of your first agent PR |
| [Lab 2 · Build a verification loop](labs/LAB-2.md) | Unit 2 | ~30 min | AGENTS.md and CI, so the agent brings evidence |
| [Lab 3 · One feature through the factory](labs/LAB-3.md) | Unit 3 | ~35 min | A plan gate, a review agent, and a working agreement |
| [Lab 4 · Green in CI, broken in production](labs/LAB-4.md) | Unit 4 | ~25 min | A closed gap and your responsibility map |

Write your answers in [labs/my-factory.md](labs/my-factory.md). It becomes the page you take back to your team.

## Repo map
```
taskboard/            the app (models, permissions, notifications, weekly digest)
tests/                the tests CI runs
docs/decisions/       decision records: the team's shared memory (D-7, D-12)
scripts/prod_check.py what real, non-admin users actually receive
.github/agent/        the agent runner (OpenHands software-agent-sdk)
.github/workflows/    agent, setup, production-like check
labs/                 lab guides and the kit you copy from
```

OpenHands components are MIT-licensed. Taskboard and the labs © Senora.dev.
