# Onboarding

Seven steps, in this order. Each ends when the person confirms it, or when it is skipped. After each one, its line in `setup.md` is set to `done` or `skipped` with today's date, by you or by the skill that carried the step out, so a later session can resume at the right place.

Keep it conversational. The person should feel they are being helped to get started, not filling in a form. Do one step at a time, and say briefly what the step is for before asking anything. If they leave partway, that is fine: the next session resumes at the first pending step.

**Offer choices wherever an answer can be picked.** Use the app's own way of offering choices, such as a question card with buttons, or a short numbered list where it has none. The person should be able to click through setup and type only what the options miss. `../../job-profile/SKILL.md` lists the options for the goal.

**Before you start, check how far setup can go today.** List the `skills/` folder, and check whether this app can schedule tasks. If a skill a step needs is missing, or nothing can be scheduled, tell the person now how far you can get and what this version does not do yet, as "When a skill is missing" in `SKILL.md` describes. Finding out at step 5 that nothing can be searched is a poor surprise.

**Start only on a yes.** Offer to set up and wait for the person to agree. Offering setup and asking where to keep the workspace can go in the same message.

| # | Step | Can be skipped | Done by | If skipped |
|---|---|---|---|---|
| 1 | Requirements | No | You | — |
| 2 | Workspace | No | You | — |
| 3 | Profile | No | `../../job-profile/SKILL.md` | — |
| 4 | Goal | No | `../../job-profile/SKILL.md` | — |
| 5 | Search plan | No | `../../job-sources/SKILL.md` | — |
| 6 | Channels | Yes | `../../job-channels/SKILL.md` | The person tells you about replies themselves |
| 7 | Routines | Yes | You, see below | The person asks for each run |

What the person can already do part-way through is in the "What each state allows" table in `SKILL.md`. Mention it when it becomes true: "Your profile and goal are done, so if you have a posting in mind I can already tell you how well it fits."

## Step 1 · Requirements

You have already announced the check, as the top of `SKILL.md` asks. Now that they have agreed to set up, add why each is needed, in a sentence each: the app keeps their search in a folder they own, and the extension is how job sites, application forms and mail are reached in the browser where they are already signed in.

There is no workspace yet to record this in. Record it as soon as step 2 has created one.

## Step 2 · Workspace

1. Offer the default place: a folder called `workspace` inside the skills folder. If they would rather keep it elsewhere, use the folder they name, as long as you can read and write there.
2. Copy everything in `workspace-template/` into it.
3. If the workspace is not the default folder, write its full path into `workspace-location.txt` in the skills folder.
4. Replace the sample data. `dashboard-data.js` ships with made-up jobs so the page has something to show. Rewrite it now with real, empty data: keep the comment at the top, set `"sample": false`, set `"updated"` to now, and leave `needsYou`, `interviews`, `drafting`, `searches` and `runs` empty, `board` with its two groups at a count of 0, and the funnel numbers at zero. Otherwise the person opens their dashboard and sees jobs that do not exist.
5. Tell them where the folder is, and that `dashboard.html` in it is a page they can open in their browser at any time. It is theirs to change.
6. Mark steps 1 and 2 `done` in `setup.md`.
7. Ask whether to keep the skills up to date, as "Asking whether to keep the skills up to date" in `SKILL.md` describes: one quick question with two choices, worded for how the folder was installed, cloned or downloaded as a ZIP. Record the answer on the `updates` line.

## Steps 3 and 4 · Profile, then goal

Follow `../../job-profile/SKILL.md` for both. Step 3 is who they are; step 4 is what they are looking for and what makes a match. Much of step 4 is usually said during step 3, and that skill saves it at once so nothing is asked twice, even if the next step happens in a later session.

## Step 5 · Search plan

Follow `../../job-sources/SKILL.md`. It turns the goal into search terms, suggests sources for someone with this profile and goal as a list to pick from, asks what else they want searched, and tests each search before saving.

## Step 6 · Channels

Follow `../../job-channels/SKILL.md`. If they would rather not connect their mail yet, mark the step `skipped` and tell them what that means: they will tell you when an employer replies, and you will record it. They can set a channel up later at any time.

## Step 7 · Routines

A routine is a scheduled run that does the work while they are away. Propose a schedule; do not just create one.

**First check that scheduling is possible.** If this app offers no way to schedule a task, do not propose a schedule you cannot create. Say so, mark the step `skipped` with the note `(not available here)`, and tell them what it means: nothing runs on its own, and they say "find me jobs" whenever they want a search.

1. Propose `find-leads` on weekday mornings, and `prepare-drafts` half an hour later, which drafts the application for any job they have confirmed so it is ready for them to check. If a channel was set up in step 6, also propose `check-replies`, at the times its `check` line in `channels.md` already gives, since that is what they chose; where the line gives none: hourly during working hours for email, twice a day for channels read through the browser. `weekly-review` is not proposed here: there is nothing to review yet, and the guide offers it after the first week.
2. Say plainly how local runs behave, because it surprises people otherwise:
   - They run on this computer, as scheduled tasks in this app. The app keeps each task's prompt, with the two paths filled in; no copy is kept in the workspace.
   - They run only while the app is open and the computer is awake. A missed run is caught up when the app next starts or the computer wakes.
   - A source or channel behind a sign-in also needs the browser open and signed in.
3. On a yes, create each one with the app's own scheduling. The prompt for each is in the skills folder under `routines/`, for example `routines/find-leads.md`. A run starts with no memory, so fill in the prompt's two placeholders with full paths before saving it: the skills folder and the workspace folder. If `routines/` has no prompt for a routine, that routine is not available yet: say so, set up the ones that are, and tell the person which is missing. The step is `done` once every routine they agreed to that exists is scheduled. Write what was scheduled on the step's line in `setup.md`, as in `7. routines: done 2026-12-01 (find-leads: weekdays 08:00; prepare-drafts: weekdays 08:30)`; later sessions use it to notice a run that did not happen.
   Each routine's file names a suggested model tier, explained in `MODELS.md`. If this app's scheduling lets you choose a model, choose the one for that tier. If it does not, tell the person which model to pick for each routine.
4. If they would rather not, mark the step `skipped`. They can ask for a run whenever they like.

## Finishing

Onboarding ends with a first search, so the person leaves with something real to look at. Offer it: "Shall I run your searches now? The first run reads up to two weeks back, so it takes a little while." On a yes, follow `../../job-discover/SKILL.md` to run the search plan once, then show them the shortlist and how to answer it: here in the conversation, or on the dashboard.

If they would rather not now, that is fine and nothing needs recording: no search has a `last run` mark yet, and the guide offers the first search at the start of the next session for exactly that reason.

Then tell them, briefly, what happens from now on. Say only what is true of this setup: if routines were set up, they find and shortlist on their own; if not, nothing runs until asked. If skills for later stages are missing from `skills/`, say what this version stops at, for example that it finds and shortlists but does not yet prepare applications. Nothing is applied to or sent without their yes, and each new conversation starts with a short briefing.
