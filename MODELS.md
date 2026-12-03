# Which model runs each skill

Most of the work in a job search follows written rules and is done many times a day. It runs well on a small, fast model. A few steps depend on judgement or on writing the employer will read, and those are worth a stronger model. This file says which is which.

The skills name three tiers, not models, so that the plan holds for any lab's assistant.

| Tier | Use it for | Claude | ChatGPT | Kimi |
|---|---|---|---|---|
| **Fast** | Work that follows written rules, and anything done in volume | Haiku | GPT-6 Luna | K2.8 Preview (`kimi-for-coding`) |
| **Balanced** | Acting in the browser where a mistake is costly | Sonnet | GPT-6.1 Terra | K3 (`k3`) |
| **Strongest** | Judgement, and writing in the person's voice | Opus | GPT-6.2 Astra | K3.1 Pro (`k3.1-pro`) |

Model names are as of December 2026 and change often. If a name here is gone, use the lab's current model for that tier.

## Skills

| Skill | Tier | Why |
|---|---|---|
| `job-search-guide` | Fast | Checks requirements, reads the workspace, gives the briefing, hands over |
| `job-inbox` | Fast | Walks through waiting decisions and records the answers |
| `job-channels` | Fast | Connects a mailbox and does a test read |
| `job-sources` | Fast | Suggests sites and turns the goal into search terms, with the person there to correct it |
| `job-discover` | Fast | Reads every new posting, the highest volume of any skill. Scoring follows the ordered rules in `WORKSPACE.md` |
| `job-track` | Fast | Reads mail, matches it to jobs, updates the tracker, drafts short replies the person approves |
| `job-review` | Fast | Counts from the tracker and the run log, with at most three suggestions |
| `job-apply` | Balanced | Fills in real forms in the browser and submits them |
| `job-profile` | Strongest | Runs once and everything later is built on it. Must read a CV accurately and never invent |
| `job-prepare-application` | Strongest | Tailors the resume and writes the letter the employer reads |
| `job-interview-prep` | Strongest | Matches likely questions to the person's own stories and finds the gaps |

## Scheduled runs

A scheduled run uses one model from start to finish, set when the run is scheduled.

| Routine | Tier |
|---|---|
| `find-leads` | Fast |
| `check-replies` | Fast |
| `weekly-review` | Fast |
| `prepare-drafts` | Strongest |

## For the assistant: how to apply this

A skill is a file you read, so it cannot change the model you are running on. Apply the plan in the two places where a model can be chosen:

1. **When you schedule a routine.** If the app's scheduling lets you choose a model, choose the one for the routine's tier. If it does not, schedule the routine anyway and tell the person which model to pick for it.
2. **When you hand over to a skill in a conversation.** If the app lets you give work to a helper that runs on a model you choose, run the skill's own work there on the model for its tier, and pass the helper the skill's path and the workspace's path. Keep everything that needs the person in the main conversation: questions, anything they must see before saying yes, and every confirmation. If the app has no such helper, carry on with the model you are on.

Two rules hold whatever the tier:

- **Never step down for a confirmation.** Showing the person the exact content and taking their yes happens in the conversation they are in.
- **When a run on a lower tier meets work from a higher one**, such as a fast scheduled run carrying out a dashboard request for an interview brief, hand that piece to a helper on the higher tier if you can. If you cannot, do it yourself and say in the run log which model wrote it.

If the person names a model themselves, use theirs.

## What this is based on

The tiers are a judgement about each skill's work, not a test result. The skills have been run end to end on Claude Opus 5.5 and Claude Sonnet 5.5 only. Nothing has been run on a fast-tier model, or on ChatGPT or Kimi. The two fast-tier choices most in need of a test are `job-discover` and `job-track`.
