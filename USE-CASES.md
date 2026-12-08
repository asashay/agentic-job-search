# Use cases

The situations the first version must handle. How each is resolved step by step follows from [STATE-MACHINE.md](STATE-MACHINE.md).

## The setup we design for

> **Both are required: the assistant's desktop app and that assistant's browser extension.**

The desktop app gives the assistant a folder on the person's computer, which is where the workspace lives. The extension runs in the person's own browser and is how nearly all the automation happens: the assistant reads job sites, fills in application forms, reads mail and drafts replies in the same browser where the person is already signed in.

| Required | What it does here | Without it |
|---|---|---|
| **The assistant's desktop app**, with access to a folder on the person's computer | Reads and writes the workspace: the profile, tracker, inbox and drafts | Nothing can be saved, so nothing can be tracked |
| **The assistant's browser extension**, connected in the person's own browser | Reads sources, fills in applications, reads and answers messages | No leads, no form filling, no reply monitoring |

| Extended | Used for |
|---|---|
| Running on a schedule, as local scheduled tasks in the desktop app | Finding leads and checking for replies while the person is away |
| A mail connector | Reading mail without the browser being open |

The web version of an assistant on its own is not supported in the first version, because it cannot write to a local folder. A cloud folder as a second home for the workspace is on the todo list in [BLUEPRINT.md](BLUEPRINT.md).

## Attended and unattended

- **Attended** — the person is in the conversation. When a skill reaches a confirmation it asks and waits.
- **Unattended** — a routine started the run. When a skill reaches a confirmation it parks it in the inbox and moves on.

### What an unattended run may and may not do

| May | May not |
|---|---|
| Read sources and channels | Submit an application |
| Capture leads, score them, shortlist matches, close non-matches | Send a message on any channel |
| Draft resumes, cover letters, form answers and replies | Start preparing a job the person has not confirmed |
| Record facts and the stage changes that follow from them (a rejection, an interview invitation, no reply by the date) | Accept, decline or withdraw |
| Add inbox items | Change the profile, goal, search plan or channels |
| Write an interview brief the person asked for | |
| Carry out the match decisions the person explicitly made and sent from the dashboard | Submit or send something approved on the dashboard, unless the person has switched that on |
| | Sign in, create an account, or handle a password or code |

## The inbox

`inbox.md` is the list of things waiting for the person.

| Item | Raised when | The person's options |
|---|---|---|
| `match` (C1) | A job was shortlisted | prepare application / later / skip |
| `input` | An application is blocked on something only the person has | supply it |
| `application` (C2) | An application is ready | approve / change / abandon |
| `reply` (C3) | A reply or follow-up was drafted | approve / edit / discard |
| `offer` (C4) | An offer arrived | accept / decline / discuss |
| `problem` | A source or channel could not be read, or a sign-in expired | fix / pause / remove |
| `question` | A skill needs something only the person knows | answer |

Every item has an id and a version of the content it shows. The person can answer it in the conversation or, for matches, applications and replies, on the dashboard. There the person clicks a choice on each item they want to decide and presses Send, which writes the page's state to `decisions.csv`; the explicit choices are carried out at the start of the next run, and anything left undecided stays waiting. An answer counts only for the version it was given on.

A resolved item is removed and recorded in the job's `log.md`. Facts the skills recorded on their own (rejections, invitations, jobs closed for no reply) are not inbox items; they appear in the briefing under "what changed".

## The use cases

### 1. Start a search

> "Help me find a job."

1. `job-search-guide` opens with the requirements, before any other question: it names the desktop app and the browser extension, checks each one, and says the result. If either is missing it explains how to get it and stops.
2. It asks whether the person has used this before; if so it connects their existing workspace instead of starting fresh. Otherwise it creates the workspace as a local folder and starts the onboarding steps, recording progress in `setup.md`.
3. `job-profile` invites the person to introduce themselves any way they like: a link to their LinkedIn profile (read through the extension), a CV, or simply talking about who they are and what they want. One is enough and any mix works. It shows what it understood and what is missing, and the person confirms. The standing answers application forms ask for (work authorisation, notice period, pay expectations, relocation, links) can be given now or the first time an application needs them.
4. The goal: the person says what they are looking for and where, in their own words. `job-profile` starts from what was already said, writes it up (roles, places, work mode, pay floor), and asks three short questions about what makes a match: what would be an obvious yes, what they could bend on, and what rules a job out. The person confirms.
5. The search plan: `job-sources` suggests where someone with this profile and goal usually finds jobs (the big boards for their country, specialist boards for their field, their target companies' pages) and asks where else the person wants to search. It turns the goal into search terms and gives each source its own searches, runs each one once, and shows sample results. The person adds, removes and rewords until it is right, then confirms.
6. Channels: `job-channels` asks where employers and recruiters reach the person, starting with email. For each channel the person signs in if needed, the skill does a test read and shows what it would pick up and what it would ignore, checks it can open a draft without sending anything, and saves the channel on a yes. If it finds applications already under way, it offers to add them to the tracker.
7. Routines: the guide proposes a schedule for `find-leads`, and for `check-replies` if a channel was set up. On a yes it sets them up as local scheduled tasks in the desktop app, and says plainly that runs happen only while the app is open and the computer is awake.
8. `job-discover` runs a first pass.
9. The person confirms matches (use case 5).

Channels and routines can each be skipped and set up later; what works without them is listed in the state machine's onboarding table. The two requirements cannot be skipped. If the person leaves partway, the next session resumes at the first pending step.

**Ends with:** a workspace, a first shortlist, and optionally routines running.

### 2. Continue a search

> "Let's continue with my job search."

The assistant remembers nothing from last time; everything is in the files. The session starts with the same requirements check as use case 1, and says so plainly if the extension is no longer connected. If setup was never finished, this becomes use case 1 resumed. If the search is paused or finished, the guide says so and offers what that state allows.

1. `job-search-guide` reads the tracker, the inbox and the routine log.
2. It briefs the person in the same three parts as the dashboard (what needs them, the funnel, what is in progress), and adds what the routines did since last time, in numbers (postings seen, new, shortlisted; messages read, recorded, drafted), what changed, what needs confirmation, what is ready to work on, and whether any routine has stopped running.
3. The person picks what to do, and the relevant skill takes over.

**Ends with:** the inbox cleared or reduced.

### 3. Add a job the person found

> "I saw this posting." (a link, pasted text, a screenshot, a recruiter's message)

1. `job-discover` reads it. If it has been seen before, the skill says so and shows where it stands. If the link is blocked, it asks the person to open it or paste the text.
2. It scores it and shows the result, with the gaps. Because the person brought it, it gets a tracker row even if the match is `none`.
3. The person confirms (C1) or skips.

**Ends with:** the job in the tracker, at `preparing` or `closed`.

### 4. Routine: find and shortlist leads

*Unattended. Typically weekdays.*

1. `job-discover` runs each active source's searches, newest first. It skips every posting it has seen before without opening it, and stops a search once it reaches results it already knows.
2. Each new posting is opened once and scored while it is open. Matches get a tracker row at `shortlisted`, with a snapshot of the posting. Non-matches are kept only as a short record in `seen.csv`, with the reason.
3. A posting that cannot be read is left unrecorded so it is tried again. If the source normally reads fine, the block is flagged with a `problem` item.
4. One `match` item is added per shortlisted job, strongest first.

**Ends with:** inbox items, and the run's stats: sources checked, postings seen, how many were new, how many were shortlisted. Nothing is prepared or submitted.

### 5. Confirm matches

> "What did you find?"

1. `job-inbox` shows the shortlist grouped by match (strong, possible), each with a few lines on why and, for possible ones, the gaps that put it there.
2. The person answers one at a time or several at once ("apply to all the strong ones").
3. Confirmed jobs move to `preparing`. Skipped ones are closed.
4. If a decision goes against the sorting (a strong match skipped), the skill asks why in one line. A reason given with a skip is turned into a rule, used from the next posting on, and confirmed with the person.

The same answers can be given on the dashboard: one click per job, then Send. Jobs left untouched stay on the shortlist. The decisions are carried out by the next run, attended or not.

**Ends with:** a queue of applications to prepare.

### 6. Prepare and submit an application

> "Let's apply to the Acme one."

1. `job-prepare-application` drafts the resume, the cover letter if one is wanted, and answers to the form's questions. This part can also run unattended, ahead of time.
2. `job-apply` checks the posting is still open and that the person has not already applied to it, then opens the application page and fills it in, without submitting.
3. If something is missing, or the page needs a sign-in, an account, or a CAPTCHA, the skill stops and hands over to the person.
4. The skill shows what will be submitted: every answer, each attached document, anything it was unsure of. **The person confirms (C2).**
5. The skill ticks the declarations the person agreed to, presses submit once, checks for the confirmation page, and records the job at `applied` with the date and a copy of what was sent. If no confirmation comes back, it does not press again: the job is held until the person finds out whether the application arrived.

An application can also be approved on the dashboard, where the resume, the cover letter and every answer are shown in full. At the start of the next conversation the assistant fills in the form for everything approved, then asks once more, with the forms filled in, before it submits them. One that no longer matches what was approved is not submitted; it is shown to the person again.

**Ends with:** the application submitted and recorded. Nothing is submitted without the person's confirmation of that exact content.

### 7. Routine: monitor replies

*Unattended, and separate from finding leads because it needs to run more often. Typically hourly for email during working hours, and twice a day for channels read through the browser.*

1. `job-track` reads each active channel for messages that arrived since that channel was last checked. Nothing older is read again.
2. If nothing is new, the run records one short line and stops. It adds nothing to the inbox.
3. Each new message is classified and recorded in the job's log. Clear facts update the tracker: an interview invitation moves the job to `interviewing`, a rejection closes it. When a message is about an interview, its details (when, format, who with, where, what to prepare) are taken out and saved to the job's `interviews.md`, which is what the dashboard's Interviews section shows. Nothing the email does not say is filled in.
4. Where a response is expected, a reply is drafted and a `reply` item is added.
5. An interview invitation or an offer does not wait for the next briefing: the person is notified straight away, where the assistant can send a notification.
6. A recruiter's approach about a job not in the tracker becomes a new lead.
7. Once a day, in the first run of the day, dates are checked. A silent job gets a drafted follow-up only if a conversation with a person has already started: someone on the employer's side has written about this job, or an interview has been held. An application nobody has answered is simply closed as `no-response` when its waiting period ends. There is at most one follow-up per stage.

**Ends with:** an up-to-date tracker, drafted replies, a refreshed dashboard, and the run's stats: channels checked, messages read, what was recorded, what was drafted. Nothing is sent.

**Privacy:** the routine looks only for job-related messages (companies, recruiters and application systems in the tracker) and records nothing else.

### 8. Reply to a message

> "What do I need to answer?"

1. `job-inbox` shows each drafted reply with the message it answers.
2. The person edits or approves. **The person confirms (C3).**
3. The skill sends it on the channel the message came from, and records it.

A reply can also be approved or edited on the dashboard. It is sent at the start of the next conversation, after one go-ahead covering everything approved, and held back if the thread has a newer message.

**Ends with:** replies sent, each one seen by the person first.

### 9. Teach a new source or channel

> "Also check this site." / "Recruiters message me on LinkedIn too."

1. `job-sources` or `job-channels` opens the site with the person and works out how to read it and, for a channel, how to reply on it.
2. It shows a sample of what it found so the person can see it works.
3. On a yes, it saves the entry, and writes the instructions as a new recipe in the workspace's `recipes/` folder.

**Ends with:** a new entry in `search-plan.md` or `channels.md`, and a recipe for it, that every later run uses.

### 10. Change what counts as a match

> "Stop showing me hybrid roles as possible." / "I would take less pay for the right company."

1. `job-profile` restates the change as it would be written in the goal, under "What makes a match".
2. On a yes, it updates `goal.md`.
3. `job-discover` re-sorts the jobs still waiting on the shortlist and says which ones moved. Jobs already confirmed, applied to or closed are left alone.
4. Postings ruled out earlier are not scored again on their own, because only a short record of them is kept. If the person asks, the skill re-reads the recent ones whose recorded reason no longer applies, where the link still works.

**Ends with:** the goal updated, and every later run sorting by it.

### 11. See where things stand

> "Show me my pipeline." / "How is the search going?"

1. The person opens `dashboard.html` in the workspace, or asks in the chat.
2. Either way they see the same parts: what is waiting for them, upcoming interviews, the funnel from shortlisted to offer with the conversion at each step, and the jobs in progress now with whose move each one is.
3. Asking about any job on it leads straight to that job.
4. On the dashboard they can also answer what is waiting: prepare application, later or skip on a match; approve, change or abandon an application; approve, edit or discard a reply. They decide as many or as few as they like and press Send. Each item shows a suggested action, but only what they explicitly clicked is sent as a decision.

**Ends with:** a clear picture, and any decisions made on the page recorded for the next run.

### 12. Prepare for an interview

> "Help me get ready for Thursday." / the **Prepare for interview** button on the dashboard

**Starting point:** a job at `interviewing` with a round whose details came from the employer's email.

1. The person asks in the chat, or clicks **Prepare for interview** on the dashboard and presses Send.
2. `job-interview-prep` reads the round's details, the saved posting, the evaluation and its gaps, what was submitted, and the profile.
3. It writes a one-page brief: the practical details, who they are meeting, what the round is likely to cover, likely questions each matched to one of the person's own stories, gaps they may be asked about, what they already told the employer, and questions to ask.
4. The dashboard shows "Brief ready" with a link. In the chat, the brief is shown and the person can ask to practise or to go deeper on any part.

This can run unattended, because nothing leaves the workspace. If the round's details change later, the brief is marked out of date.

**Ends with:** `jobs/<id>/interview-prep.md`. Nothing is invented: every story in it comes from the profile.

### Later, kept light for now

- **Offer** — comparing and negotiating.

## Channels

A channel is a place where messages about applications arrive and can be answered. Email is the main one. Others are added the same way sources are: as entries in a workspace file, `channels.md`.

```markdown
## work-search-mail
- type: email
- recipe: email-gmail
- via: mail connector
- account: lena.fischer@example.com
- where: https://mail.google.com
- scope: whole mailbox, by search
- check: hourly, 08:00 to 19:00 on weekdays
- look for: messages from companies, recruiters and application systems in the tracker
- reply: draft in the thread; send only after confirmation
- can send: drafts only
- status: active
```

| Type | What it is |
|---|---|
| `email` | A mail connector if the assistant has one (it works without the browser open), otherwise webmail in the person's browser |
| `linkedin-messages` | LinkedIn's message inbox |
| `custom` | Any other platform. Its recipe is written into the workspace's `recipes/` folder when the person teaches it |

Tracking relies mostly on email. Other channels add coverage where recruiters actually write.

How to read and reply on each channel is a recipe: one file of plain instructions per platform, named by the entry's `recipe:` line. Recipes are described in [BLUEPRINT.md](BLUEPRINT.md).

## Routines

A routine is a short ready-made prompt in `routines/`, scheduled as a local task in the assistant's desktop app. Routines run on the person's own computer, because that is where the workspace folder and the signed-in browser are; a cloud-scheduled run can reach neither. Each run starts fresh, so the prompt names the workspace folder and tells the assistant to read `WORKSPACE.md` first.

| Routine | Runs | Typical schedule |
|---|---|---|
| `find-leads` | `job-discover` | weekdays, morning |
| `prepare-drafts` | `job-prepare-application` for confirmed jobs | after matches are confirmed |
| `check-replies` | `job-track` on each channel, new messages only | hourly for email during working hours; twice a day for channels read through the browser |
| `weekly-review` | `job-review`: what is stalled, which sources and channels are working | weekly |

### Why replies are checked more often than leads

A new posting can wait until tomorrow morning; an interview invitation should not. So the two routines are scheduled separately.

| | `find-leads` | `check-replies` |
|---|---|---|
| How often | Once a day, weekdays | Hourly for email; twice a day for browser channels |
| What a run costs | Runs every search and opens every new posting | Reads only messages newer than the last check, and usually finds none |
| What it needs | The browser, for signed-in sources | Nothing but a mail connector for email; the browser for other channels |
| When nothing is new | Records its stats | Records one short line and stays quiet |
| Urgent results | None | An invitation or an offer is notified straight away |

Each channel carries its own `check:` line and `last checked:` mark, so email can be read hourly while LinkedIn messages, which go through the browser and a site that limits automated activity, are read twice a day. These are defaults the person can change.

### Run stats

Every run of a routine, scheduled or asked for, ends by recording what it did in numbers. The same numbers appear in three places: as the run's closing message (so they show in the desktop app's run history), as an entry in `routine-log.md`, and in the next briefing.

**`find-leads` records:**

| Stat | Meaning |
|---|---|
| Sources checked | How many active sources were read, out of how many, and which could not be |
| Searches run | How many searches were run across those sources |
| Postings seen | Every result looked at in the search lists |
| Already known | Seen before: skipped from the list without opening, or opened and matched to a job already tracked (another source, or a repost) |
| Opened | Postings actually opened and read. This is the number the run tries to keep small |
| New | Read and scored for the first time in this run |
| Shortlisted | How many of the new ones matched, split into strong and possible |
| No match | How many of the new ones were ruled out and kept as a short record only |
| Blocked | Postings that could not be read in full. They are not recorded, so they are tried again next run |
| Inbox items added | What is now waiting for the person |
| By source | Seen, new and shortlisted for each source |

**`check-replies` records:**

| Stat | Meaning |
|---|---|
| Channels checked | How many were read, out of how many, and which could not be |
| Messages read | Messages looked at since the last run |
| About tracked jobs | How many belonged to a job in the tracker |
| Recorded | Facts written to the tracker, by kind: invitations, rejections, offers, other |
| Replies drafted, follow-ups drafted | Drafts now waiting for confirmation. Follow-ups are drafted only where a conversation with a person has started |
| Closed as no response | Jobs whose waiting period ran out |
| New recruiter approaches | Messages that became new leads |
| Not job-related | Counted and ignored; nothing about them is recorded |
| Inbox items added | What is now waiting for the person |

`prepare-drafts` records applications drafted and how many are blocked on something only the person has. `weekly-review` reports totals rather than adding its own.

**What an entry looks like:**

```markdown
## 2026-12-01 08:04 · find-leads · partial
- sources checked: 4 of 5 (alumni-board: sign-in expired)
- searches run: 9
- postings seen: 142
- already known: 118 (115 skipped from the list, 3 matched after opening)
- opened: 27
- blocked: 0
- new: 24
- shortlisted: 7 (3 strong, 4 possible)
- no match: 17
- inbox items added: 8
- by source and search (seen / new / shortlisted):
  - linkedin-jobs: 61 / 9 / 4
    - "senior product manager": 40 / 6 / 4
    - "group product manager": 21 / 3 / 0
  - stepstone: 48 / 11 / 2
  - web-search: 30 / 3 / 0
  - acme-careers: 3 / 1 / 1

## 2026-12-01 13:02 · check-replies · complete
- channels checked: 2 of 2
- messages read: 11
- about tracked jobs: 6
- recorded: 1 interview invitation, 2 rejections, 3 other
- replies drafted: 2
- follow-ups drafted: 1
- closed as no response: 1
- new recruiter approaches: 1
- not job-related: 4
- inbox items added: 3
```

Rules for the numbers:

- **Counted, never estimated.** If something could not be counted, the line says so instead of showing a guess.
- **They add up.** Postings seen is already known plus new plus blocked; opened is new plus those matched after opening plus blocked; new is shortlisted plus no match. A run checks this before writing the entry.
- **A first run is marked.** The first run of a search has no history, so it reads up to a fixed limit and says so.
- **Every run has a status**: `complete`, `partial` (something could not be read; it is named), `nothing to do`, or `stopped` (with the reason, such as setup unfinished or the extension not connected).
- **Zero is reported as zero.** A source that returned nothing still gets its line.
- **A sudden drop is a warning.** A source that normally returns postings and now returns none is more likely broken than empty, so the run raises a `problem` item for it.
- **A late run says so.** If the run was caught up after the app was closed or the computer was asleep, the entry notes when it was due.

**How the person sees them.** The next conversation opens with the totals since they were last here, for example: "Three lead runs since Friday: 310 postings seen, 41 new, 12 shortlisted, of which 3 strong. One source could not be read." `weekly-review` turns the log into trends: which sources and searches produce shortlisted jobs, which produce only noise, and whether any routine has been missing runs.

### Running and stopping

Setting up, changing or stopping a routine is the person's decision. Each run adds an entry to `routine-log.md`, which is also how the guide notices a routine that has silently stopped. A routine runs only while the desktop app is open and the computer is awake; a missed run is caught up when the app next starts or the computer wakes. A source behind a sign-in also needs the browser open and signed in.
