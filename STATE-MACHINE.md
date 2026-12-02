# State machine

The single reference for "where is this, and what happens next". Any request from the person and any scheduled run is resolved by reading the layers from the top down.

Every section below has the same shape: a diagram first, then how to read it, then the detail.

## Requirements, checked before anything else

> **Both are required: the assistant's desktop app, with access to a local folder, and the assistant's browser extension, connected in the person's own browser.**

The desktop app is how the workspace is read and written. The extension is how every source, application form and message is reached. The skills check for both at the start of every session and every routine run. If one is missing, the assistant says which one, says how to get it, and does nothing else except explain how this works or give a quick opinion on one posting.

## The layers at a glance

```mermaid
flowchart TB
    subgraph L0["Layer 0 · User: is this person set up?"]
        direction LR
        new([new]) --> onboarding([onboarding]) --> onboarded([onboarded])
    end
    subgraph L1["Layer 1 · Search: is the search running?"]
        direction LR
        active([active]) <--> paused([paused])
        active --> finished([finished])
    end
    subgraph L2["Layer 2 · Job: how far has this job got?"]
        direction LR
        lead([lead]) --> shortlisted([shortlisted]) --> preparing([preparing]) --> applied([applied]) --> interviewing([interviewing]) --> offer([offer]) --> accepted([accepted])
    end
    subgraph L3["Layer 3 · Step: whose move is it on this job?"]
        direction LR
        skill([the skill]) ~~~ person([the person]) ~~~ waiting([the employer, or a date])
    end
    L0 -- "inside onboarded" --> L1
    L1 -- "inside active, one per posting" --> L2
    L2 -- "inside each stage" --> L3
```

**How to read it.** Each band is one layer, and each layer lives inside one state of the band above it. A search only exists for an onboarded person. A job only moves while a search exists. A step only exists inside a job's current stage.

| Layer | Question it answers | States | Lives inside |
|---|---|---|---|
| **0 · User** | Is this person set up? | `new` · `onboarding` · `onboarded` | — |
| **1 · Search** | Is the search running? | `active` · `paused` · `finished` | `onboarded` |
| **2 · Job** | How far has this job got? | `lead` → … → `accepted`, or `closed` | a search |
| **3 · Step** | Whose move is it on this job? | a few per stage | a job stage |

To decide anything, start at layer 0 and go down only as far as the request needs. The [last section](#how-to-proceed-in-any-scenario) draws that as one decision path.

---

## Layer 0 · User

### The three states

```mermaid
stateDiagram-v2
    direction LR
    [*] --> new
    new --> onboarding: requirements met, person agrees to set up
    new --> onboarded: existing workspace connected
    onboarding --> onboarded: every setup step done or skipped
    onboarded --> onboarding: a required piece is removed or reset
```

**How to read it.** Everyone starts at `new`, and nobody leaves it without the desktop app and the browser extension. The usual path runs left to right through `onboarding`. The arrow that skips `onboarding` is for a returning person whose workspace already exists. The arrow back is rare: it fires only if something required, such as the profile, is deleted or reset.

| State | How to tell | In one line |
|---|---|---|
| `new` | No workspace can be found, or a requirement is missing | First time here, or the workspace has not been connected yet |
| `onboarding` | A workspace exists and `setup.md` has a step still pending | Setup has started and is not finished |
| `onboarded` | Every step in `setup.md` is done or skipped | Ready to work |

**Before treating someone as `new`, ask whether they have used this before.** A returning person on a new assistant or device has a workspace somewhere; connecting it takes them straight to `onboarded`. Starting fresh by mistake would create a second tracker and break the "never apply twice" guarantee.

### Onboarding steps, and what each one unlocks

The sub-machine inside `onboarding`.

```mermaid
flowchart TB
    subgraph setup["Setup, in order"]
        s1["1 · Requirements check<br/>desktop app and browser extension"] --> s2["2 · Workspace"] --> s3["3 · Profile<br/>who they are"] --> s4["4 · Goal<br/>what and where"] --> s5["5 · Search plan<br/>sources and searches"] --> s6["6 · Channels<br/>optional"] --> s7["7 · Routines<br/>optional, run locally"] --> first["First discovery pass"]
    end
    first --> done(["onboarded"])

    s4 -.-> u1{{"Unlocked: score a job the person brings"}}
    s5 -.-> u2{{"Unlocked: find and shortlist leads"}}
    done -.-> u3{{"Unlocked: prepare and submit applications,<br/>monitor replies"}}

    classDef optional stroke-dasharray: 5 4
    classDef gate stroke-width:3px
    class s6,s7 optional
    class s1 gate
```

**How to read it.** Setup runs top to bottom, one step at a time, and each step ends when the person confirms it. The heavy box at the top is the gate: setup does not start until both requirements are in place. Dashed boxes can be skipped and done later. The hexagons show what the person can already ask for at that point, so nobody has to finish all seven steps before getting anything useful.

| # | Step | Required | What it produces | If skipped |
|---|---|---|---|---|
| 1 | Requirements check | **Yes, both** | Confirmation that the desktop app can read and write a local folder, and that the browser extension is connected | Cannot be skipped |
| 2 | Workspace | Yes | The local folder, from the template | — |
| 3 | Profile | Yes, from at least one of: LinkedIn profile, CV, conversation | `profile.md` | — |
| 4 | Goal | Yes: at least one kind of role and one place | `goal.md`: what the person is looking for and where, in their words and written up | — |
| 5 | Search plan | Yes: at least one source that returns results | `search-plan.md`: the search terms, and each source with the searches to run on it | — |
| 6 | Channels | No | `channels.md`, starting with email | The person reports replies themselves |
| 7 | Routines | No, but proposed by default | Local scheduled tasks in the desktop app: `find-leads`, and `check-replies` if a channel exists | The person asks for each run |

**Step 1 is said out loud, first, before any other question.** The guide names the two requirements, checks each one, and tells the person the result. If either is missing it stops there and explains how to get it.

Progress is kept in `setup.md`, one line per step: `done`, `skipped` or `pending`, with the date. That file is the only thing layer 0 reads, so the state is never guessed. The requirements are the exception: they are checked again every session, because an extension can be disconnected at any time.

Onboarding ends with a first discovery pass, so the person leaves setup with a shortlist to look at.

### Step 3 in detail · Profile

```mermaid
flowchart TB
    subgraph ways["Three ways in: at least one, any mix"]
        li["LinkedIn profile<br/>read through the extension"]
        cv["CV or resume<br/>a file or pasted text"]
        talk["Conversation<br/>the person just talks"]
    end
    li --> draft["Draft profile"]
    cv --> draft
    talk --> draft
    draft --> show["Show what was understood<br/>and what is missing"]
    show -- "person adds or corrects" --> draft
    show == "person confirms" ==> saved(["profile.md saved"])
    talk -.-> plan{{"What they say they want<br/>is kept for step 4"}}
```

**How to read it.** The person introduces themselves in whichever way is easiest. One way in is enough to proceed; two or three give a fuller profile. Everything lands in one draft, the skill shows what it understood and what is still missing, and the step ends when the person confirms.

The guide opens the step with one invitation, not a questionnaire: *"Tell me about yourself any way you like. Paste your LinkedIn link, drop in a CV, or just start talking about who you are and what you are looking for. One is enough; more is better."*

| Way in | What the person does | What the skill does |
|---|---|---|
| **LinkedIn profile** | Gives the link to their own profile | Opens it through the browser extension, in the person's signed-in browser, and reads the page: headline, about, experience, education, skills |
| **CV or resume** | Attaches the file or pastes the text | Reads it |
| **Conversation** | Just starts talking: who they are, what they have done, what they want next | Listens, and asks a short follow-up only where something essential is missing |

Rules for this step:

- **At least one way in.** Without any, the step stays pending and nothing later can run.
- **A thin profile is allowed.** The minimum is enough to judge a posting against: recent experience, main skills, and what the person is looking for. Gaps are listed, not blocking, and the profile can be added to at any time.
- **When two inputs disagree** (a date, a title), the skill asks which is right. It never picks silently.
- **Nothing is invented.** Only what the person supplied or said goes into `profile.md`, which records which ways in it was built from.
- **What the person says they want is not asked twice.** Target roles, locations, pay and dealbreakers mentioned here are carried into step 4 as a draft goal.
- **LinkedIn is read once, and only the person's own profile.** The same site-terms caution applies as for any signed-in source. The alternative with no automated reading is LinkedIn's own "Save to PDF" on the profile page, handed over as a CV.
- **Conversation only means there is no resume document yet.** Before the first application, `job-prepare-application` builds one from the profile for the person to confirm, or they can supply a CV at any point.
- **Standing form answers** (work authorisation, notice period, pay expectations, relocation, links) can be given now or the first time an application needs them.

### Steps 4 and 5 in detail · Goal, then search plan

```mermaid
flowchart TB
    subgraph s4["Step 4 · Goal"]
        say["Person describes what they want<br/>in their own words"] --> matchq["Skill asks four short questions<br/>about what makes a match"]
        matchq --> goal["Skill writes it up: roles, places, pay,<br/>and what makes a strong, possible or unlikely match"]
    end
    subgraph s5["Step 5 · Search plan"]
        suggest["Skill suggests sources<br/>for someone like them"]
        ask["Skill asks where else<br/>the person wants to search"]
        list["Source list, each source<br/>with its own searches"]
        test["Every search is run once,<br/>sample results shown"]
        suggest --> list
        ask --> list
        list --> test
        test -- "person changes sources or terms" --> list
    end
    goal == "person confirms the goal" ==> suggest
    goal ==> ask
    test == "person confirms the plan" ==> ready(["Searches ready to run"])
```

**How to read it.** The goal says what the person wants; the search plan says exactly where and how the assistant will look for it. The plan is built from the goal and the profile, never the other way round, so the person only describes what they want once and the skill does the translation into sites and queries.

#### Step 4 · Goal

The person says what they are looking for and where, in plain language. Much of it has usually been said already in step 3, so the skill starts from that and only asks about what is missing. It then writes the goal up and the person confirms it.

```markdown
# Goal

## In my words
A senior product role at a B2B software company, ideally fintech. Berlin or remote
in the EU. Not agencies, not crypto. At least €95k. I can start in two months.

## Written up
- roles: Senior Product Manager, Group Product Manager, Product Lead
- where: Berlin; remote within the EU
- work mode: hybrid or remote
- pay floor: €95,000
- target companies: none named yet
- timing: available from February 2027
- follow-ups: only in a conversation

## What makes a match
- strong when: senior or lead title; B2B software; remote or Berlin; pay at or above the floor
- still possible if: pay up to 10% under the floor with equity; hybrid up to three days a week; an industry other than fintech
- a stretch if: director-level title; asks for people-management experience I do not have yet; fluent German required
- never: agencies, crypto, contract roles
```

- **The minimum is one kind of role and one place** ("remote" and "anywhere" count as places). Everything else is optional and can be added later.
- **The person's own words are kept** next to the written-up version, so nothing is lost in translation and the scoring skill can read both.
- **The goal is what leads are scored against**, together with the profile.

**Four short questions about what makes a match.** Once the basics are down, the skill asks these one at a time, in plain words. Any of them can be skipped; a skipped one falls back to the default rule under [match levels](#match-levels).

| The skill asks | Goes into | Effect on sorting |
|---|---|---|
| "What would make a job an obvious yes for you?" | `strong when` | A job that fits all of it, with no gaps, is `strong` |
| "What could you live without, or bend on?" | `still possible if` | A job whose only gaps are on this list is `possible` |
| "What would be a stretch: you would still want to see it, but doubt it fits?" | `a stretch if` | A job with a gap on this list is `unlikely` |
| "What rules a job out, whatever else it offers?" | `never` | The job is ruled out as `no-match` |

Gaps run in two directions, and the skill asks about both:

- **Where the job falls short of what the person wants:** pay, place, work mode, industry, company size.
- **Where the person falls short of what the job asks:** years of experience, a missing skill or language, a step up in seniority.

How the answers are used afterwards:

- **Every shortlisted job names its gaps.** A `possible` or `unlikely` match says which gap put it there, in the person's own terms, so the sorting can be checked at a glance.
- **It can be changed at any time, in a sentence.** "Treat hybrid as a stretch from now on" or "pay under the floor is never fine" is enough. `job-profile` updates the goal, the next run uses it, and jobs still waiting on the shortlist are re-sorted, with the person told which ones moved.
- **Decisions that contradict the answers prompt a question.** When the person skips a strong match or applies to an unlikely one, the skill asks why in one line and offers to add the answer here. Nothing is added without a yes.
- **A gap nobody mentioned is not guessed into a category.** The skill uses its judgement, says that it did, and offers to record the person's view.

#### Step 5 · Search plan

The search plan is the list of sources and, for each source, the exact searches that will be run on it.

**Where the suggestions come from.** The skill works out where someone with this profile and this goal usually finds jobs, and proposes three to six sources, each with a one-line reason and its searches already filled in.

| The skill looks at | And suggests |
|---|---|
| Country and city in the goal | The biggest general job boards there. LinkedIn and Indeed almost everywhere; then the local leaders, for example StepStone and XING in Germany, Reed and Totaljobs in the UK, SEEK in Australia, Naukri in India |
| Field and seniority in the profile | Specialist boards for that field, for example startup and tech boards for a software role |
| Remote work in the goal | Remote-only boards |
| Target companies in the goal | Each company's careers page or public job board |
| Public-sector interest | The government job site for that country |
| Always | One web search per search term, as a catch-all |

The default list by country and field lives with the skill, in `skills/job-sources/references/default-sources.md`. It needs checking country by country when that file is written.

**The person is always asked too:** *"Where else do you look, or want me to look?"* A site, a company, a community board or a single link all count, and anything the skill has no recipe for is taught on the spot, which writes a new recipe into the workspace.

**Search terms and searches.** The skill turns the goal's roles into search terms: the phrases to type into a search box, including common variants of each title. Each source then gets its own searches, built from those terms and that site's filters.

```markdown
# Search plan
- state: active

## Search terms
- "senior product manager"
- "group product manager"
- "product lead" fintech

## Sources

### linkedin-jobs
- type: saved-search
- recipe: linkedin-jobs
- access: signed-in
- where: https://www.linkedin.com/jobs/
- searches:
  - "senior product manager" · Berlin · hybrid or remote · posted in the past week
  - "group product manager" · European Union · remote · posted in the past week
- status: active

### acme-careers
- type: company-page
- recipe: company-page
- access: public
- where: https://acme.example/careers
- look for: product roles, Berlin or remote
- status: active
```

- **The person can change anything**: keep all suggestions with one word, drop a source, add their own, reword or add search terms. Changing a search term rebuilds the searches that use it.
- **A search is a term plus that site's filters** (place, work mode, date posted). A company page has no search, only a link and what to look for.
- **Every search is run once during setup** and a few sample results are shown. Too many, too few or off-target results are fixed before the plan is saved.
- **The minimum is one source that returns results.**
- **When the goal changes later, the skill proposes the matching changes to the plan.** Nothing in the plan changes without the person's yes.
- **Sites behind a sign-in** carry the same site-terms caution as in the [lead stage spec](stages/01-lead.md), stated when the source is added.

### Step 6 in detail · Channels

```mermaid
flowchart TB
    ask["Skill asks where employers<br/>and recruiters write to the person"] --> pick["Person picks channels:<br/>email, LinkedIn messages, others"]
    ask -. "person skips" .-> none["Person reports replies themselves"]
    pick --> signin["Person signs in to each one,<br/>if not signed in already"]
    signin --> test["Skill does a test read: shows what<br/>it would pick up and what it would ignore"]
    test --> draft["Skill checks it can open a draft reply<br/>nothing is sent"]
    test -. "finds applications already under way" .-> addold{{"Offer: add them to the tracker"}}
    draft == "person confirms" ==> saved(["channels.md saved"])
```

**How to read it.** A channel is set up by trying it: the person points at where messages arrive, the skill reads a little and shows exactly what it would and would not look at, and only then is the channel saved. Nothing is sent during setup.

The skill opens with a suggestion based on what it already knows: the email address on the CV or profile, and LinkedIn messages if LinkedIn is one of the sources. Then it asks: *"Where do employers and recruiters usually reach you?"*

| Channel | How it is connected | What setup checks |
|---|---|---|
| **Email** | A mail connector if the assistant has one (preferred: it works without the browser open). Otherwise the webmail page, through the browser extension. | It can find recent job-related mail and open a draft in a thread |
| **LinkedIn messages** | The message inbox, through the browser extension, in the person's signed-in browser | It can read the inbox list and open a draft reply |
| **Anything else** | Taught on the spot: the person shows where messages are and how a reply is written, and the skill writes that down as a new recipe in the workspace's `recipes/` folder | The recipe works when followed once |

Each channel uses one recipe: a file of plain instructions for reading and replying on that platform. Email and LinkedIn messages have built-in recipes that ship with the skills; they are described in [BLUEPRINT.md](BLUEPRINT.md) under "Recipes".

What gets saved, one entry per channel:

```markdown
## personal-mail
- type: email
- recipe: email-gmail
- via: mail connector
- account: lena.fischer@example.com
- where: https://mail.google.com
- scope: whole mailbox, by search
- check: hourly, 08:00 to 19:00 on weekdays
- look for: messages from companies, recruiters and application systems in the tracker; new approaches from recruiters
- reply: draft in the thread; send only after confirmation
- can send: drafts only
- status: active
- added: 2026-11-30
```

- **The test read is the privacy check.** The person sees which messages would be picked up and which would be ignored before anything is saved. If the scope is wrong, it is narrowed first: a label, a folder, or a separate job-search address all work.
- **Only job-related messages are read**, and nothing else is recorded.
- **The person signs in.** The skill never enters a password or a code.
- **Applications already under way are offered, not imported silently.** If the test read finds confirmations or interview mail for jobs applied to before this setup, the skill offers to add them to the tracker at the right stage, so they are tracked and never applied to twice.
- **Skipping is fine.** Without a channel the person tells the assistant what happened and it records it.
- **A channel can be added at any time**, the same way.

### Step 7 in detail · Routines

```mermaid
flowchart TB
    plan(["Searches and channels ready"]) --> propose["Skill proposes a schedule<br/>for find-leads and check-replies"]
    propose == "person confirms or changes it" ==> task["Local scheduled tasks<br/>in the desktop app"]
    propose -. "person skips" .-> manual["Runs only when the person asks"]
    task --> run["Each run: do the work,<br/>add inbox items, log its stats"]
    run --> brief(["Next conversation opens<br/>with what was found"])
```

**How to read it.** Once the searches and channels exist, the only open question is how often to run them. The skill proposes a schedule, the person confirms or changes it, and from then on the work happens on its own and the results wait in the inbox.

> **Routines run locally, on the person's own computer.** They are scheduled tasks in the assistant's desktop app. They have to be local: the workspace is a local folder and the browser is the person's own, and a cloud-scheduled run can reach neither.

What that means for the person, said plainly when the routine is set up:

| Condition | If it is not met |
|---|---|
| The desktop app is open | The run waits and is caught up the next time the app starts |
| The computer is awake | The run is skipped while asleep and caught up on wake (only the most recent missed run) |
| The browser is open and signed in, for sources behind a sign-in | Public sources are still searched; the others raise a `problem` item |

- **A routine is a ready-made prompt** in `routines/`, registered with the app's scheduler by the guide. Each run starts fresh with no memory, so the prompt is self-contained: it names the workspace folder and says "read `WORKSPACE.md`, then run `find-leads`".
- **Two routines are proposed here.** `find-leads` runs the search plan, typically on weekday mornings. `check-replies` reads the channels for new messages and runs more often, typically hourly for email and twice a day for channels read through the browser; it is proposed only if a channel was set up in step 6. `prepare-drafts` and `weekly-review` are offered later, when there is something for them to do.
- **Skipping is fine.** Without a routine the person asks for each run, and nothing else changes.
- **The schedule is the person's.** Changing or stopping a routine is always their decision.
- **Every run refreshes the dashboard.** `dashboard.html` in the workspace shows what is waiting for the person, the funnel, and the jobs in progress; it is described in [BLUEPRINT.md](BLUEPRINT.md) under "The dashboard".
- **Every run reports its stats.** How many sources or channels were checked, how many postings or messages were seen, how many were new, and how many were shortlisted or drafted. The numbers close the run, go into `routine-log.md`, and open the next briefing. The full list is in [USE-CASES.md](USE-CASES.md) under "Run stats". The log is also how a routine that has silently stopped is noticed.
- **To test before building:** whether an unattended scheduled run can use the browser extension without stopping at a permission prompt. If it cannot, unattended runs cover public sources only and signed-in sources are searched when the person is present.

### What each state allows

The same information as the diagram above, as a lookup table.

| The person asks to… | `new` | `onboarding` | `onboarded` |
|---|---|---|---|
| Hear what this does and how it works | Yes | Yes | Yes |
| Get a quick opinion on one posting, nothing saved | Yes, against a resume they paste | Yes | Use the full flow instead |
| Start or continue setup | Yes: this is the main path | Yes: resume at the first pending step | Yes: change any piece |
| Add a job they found and have it scored | No: offer setup | Once the profile and goal are done | Yes |
| Have leads found and shortlisted | No | Once profile, goal and search plan are done | Yes |
| Have an application prepared | No | No | Yes |
| Have an application filled in and submitted | No | No | Yes |
| Have replies monitored and answers drafted | No | No | Yes, if a channel is set up |
| Schedule routines | No | Once the search plan is done | Yes |

"No" never means a dead end: the assistant says what is missing and offers to do that setup step now.

**A routine that starts in `new` or `onboarding` does nothing** except leave one `question` item saying setup is unfinished.

---

## Layer 1 · Search

Only exists once the person is `onboarded`.

```mermaid
stateDiagram-v2
    direction LR
    active: active (everything runs)
    paused: paused (replies only)
    finished: finished (nothing runs)

    [*] --> active
    active --> paused: person pauses
    paused --> active: person resumes
    active --> finished: offer accepted, or person stops
    paused --> finished: person stops
    finished --> active: person starts a new search
```

**How to read it.** A search starts `active` as soon as onboarding ends. Every arrow is the person's decision; the skills never pause, resume or finish a search themselves. Accepting an offer only proposes `finished`, and the person confirms.

| State | Finding and shortlisting | Preparing and applying | Tracking replies | Routines |
|---|---|---|---|---|
| `active` | Yes | Yes | Yes | Run |
| `paused` | No | Only applications already started, if the person asks | Yes | Only `check-replies` |
| `finished` | No | No | No. Open applications are withdrawn or left, as the person chooses | None |

The state is one line in `search-plan.md`.

**Coming back after a gap.** If nothing has happened for a few weeks, the first session back starts with a short check before any new work: is the profile still right, is the goal still right, does the search plan still fit it, and are the shortlisted and in-progress postings still open?

**Starting a new search** keeps the profile, channels and the whole tracker. The person re-confirms the goal, and the search plan is adjusted to it.

---

## Layer 2 · Job

One machine per posting.

```mermaid
flowchart TB
    lead(["lead"]) -- "skill scores it as a match" --> shortlisted(["shortlisted"])
    shortlisted == "C1 · person confirms the match" ==> preparing(["preparing"])
    preparing == "C2 · person confirms, skill submits" ==> applied(["applied"])
    applied -- "employer invites" --> interviewing(["interviewing<br/>repeating rounds"])
    interviewing -- "employer offers" --> offer(["offer"])
    offer == "C4 · person accepts" ==> accepted(["accepted"])

    lead -. "no-match" .-> closed(["closed"])
    shortlisted -. "skipped" .-> closed
    preparing -. "skipped, expired" .-> closed
    applied -. "rejected, no-response" .-> closed
    interviewing -. "rejected, withdrawn" .-> closed
    offer -. "withdrawn" .-> closed
```

**How to read it.** A job moves down the left-hand line one stage at a time. Thin arrows happen on their own: the skill does the work or records what the employer did. Thick arrows are the person's confirmations, and nothing crosses one without a yes. Dotted arrows are the ways out: a job can leave the line from any stage before `accepted`, and the label is the reason it is closed with. (C3, confirming a message before it is sent, is not on this diagram because sending a message does not change the stage.)

| Stage | What happens here | Moves forward when |
|---|---|---|
| `lead` | A posting is found, read and scored in one pass. Only a tip with no posting yet waits here | the skill scores it as a match (automatic) |
| `shortlisted` | Sorted by match and waiting for the person | **the person confirms the match** |
| `preparing` | Resume, letter and answers are drafted; the form is filled in | **the person confirms the application**, then the skill submits |
| `applied` | Submitted and recorded; replies are watched for | a reply invites the person to talk (recorded automatically) |
| `interviewing` | Every conversation with the employer, in repeating rounds | the employer makes an offer (recorded automatically) |
| `offer` | Offer in hand | **the person accepts** |
| `accepted` | Done | — |

### Match levels

What "the skill scores it as a match" means. The level is stored in the tracker's `match` column. The person's own answers in the goal, under "What makes a match", decide the level; the default rule applies only where they gave no answer.

| Match | From the person's answers | Default rule, if they gave none | What happens |
|---|---|---|---|
| `strong` | Fits `strong when`, with no gaps | Meets the must-haves and most of the nice-to-haves | Shortlisted, shown first |
| `possible` | Its only gaps are on the `still possible if` list | Meets the must-haves with gaps | Shortlisted, with its gaps named |
| `unlikely` | Has a gap on the `a stretch if` list | A stretch, but not ruled out | Shortlisted, shown last, with its gaps named |
| `none` | Hits something on the `never` list | Breaks a dealbreaker or misses the must-haves | Kept as a short record in `seen.csv`, with no tracker row unless the person brought the posting. Never shown unless the person asks |

### Closed

The dotted arrows. The reason is kept as the job's step.

| Reason | Set by | When |
|---|---|---|
| `no-match` | Skill | Scored as no match. A posting found by a search is kept only as a short record in `seen.csv`; one the person brought is kept in the tracker as closed |
| `skipped` | Person | The person declines a shortlisted job or abandons an application |
| `expired` | Skill | The posting closed before the application went in |
| `rejected` | Skill | The employer said no |
| `no-response` | Skill | The waiting period passed with no reply |
| `withdrawn` | Person | The person pulled out or declined the offer |

Closed jobs stay in the tracker for good, and every posting that has been read stays in `seen.csv`. Together they stop the same posting being opened, shortlisted or applied to twice. Any closed job can be reopened: by the person at any time, or by the skill when a late reply arrives.

### Following up when there is no reply

Silence after an application usually means no, and chasing it rarely changes the answer. So a follow-up is suggested only **once a conversation with a person has started**, and only in a place the assistant can track.

A conversation has started when a real person on the employer's side has written to the person about this job, on a channel the assistant reads: a recruiter, a hiring manager, a coordinator arranging an interview. From then on there is a thread to reply in and someone who may simply be behind. These do not count:

- an automated "we received your application" message
- a name shown on the posting, or a referrer's name, when that person has not written
- an application system or a no-reply address

| Situation | What happens when the date passes |
|---|---|
| Applied, and no person has written yet | Nothing is sent. After the waiting period the job is closed as `no-response` |
| A person has written about this job and then gone quiet | One follow-up is drafted, as a reply in the same thread, for the person to approve |
| An interview has been held and their answer is overdue | One follow-up is drafted, in the same thread |
| One follow-up has gone out and is still unanswered | The job is closed as `no-response`. There is never a second follow-up |
| The posting has closed | Nothing is sent |
| An offer or a deadline arrives from somewhere else | The assistant offers to draft a nudge to every other live job where a conversation has started |

- **A follow-up is suggested, never sent.** It is a drafted reply the person approves (C3) like any other.
- **One per stage, then stop.**
- **No response is not a rejection.** It keeps its own reason, and a late reply reopens the job.
- **The tracker's `contact` column is filled when the conversation starts**, with the person who wrote and the channel they wrote on. An empty `contact` means there is nobody to follow up with.
- **A conversation that happened somewhere the assistant cannot read**, such as a phone call, counts once the person tells the assistant about it and there is an address to write to.
- **The person can change the policy** with one line in `goal.md`, `follow-ups:`, set to `only in a conversation` (the default), `never`, or `always once`.

Default waiting times, which the person can change:

| Case | Wait |
|---|---|
| Applied, no conversation, before closing as no response | 30 days |
| After a person's last message, before the follow-up | 7 working days |
| After an interview, before the follow-up | 2 working days past the date they gave, or 5 working days if they gave none |
| After a follow-up, before closing as no response | 7 working days |

---

## Layer 3 · Step

The steps inside each stage, coloured by who has to move next.

```mermaid
flowchart TB
    subgraph g1[" "]
        captured["lead · captured<br/>Skill"]
    end
    subgraph g2[" "]
        toconfirm["shortlisted · to-confirm<br/>Person · C1"]
    end
    subgraph g3[" "]
        drafting["preparing · drafting<br/>Skill"]
        needs["preparing · needs-input<br/>Person"]
        ready["preparing · ready<br/>Person · C2"]
    end
    subgraph g4[" "]
        appwait["applied · waiting<br/>Waiting"]
    end
    subgraph g5[" "]
        tosched["interviewing · to-schedule<br/>Person · C3"]
        scheduled["interviewing · scheduled<br/>Waiting"]
        awaiting["interviewing · awaiting-result<br/>Waiting"]
    end
    subgraph g6[" "]
        todecide["offer · to-decide<br/>Person · C4"]
    end

    captured -- "scored as a match" --> toconfirm
    toconfirm -- "match confirmed" --> drafting
    drafting -- "needs an answer" --> needs
    needs -- "answered" --> drafting
    drafting -- "form filled in" --> ready
    ready -- "changes" --> drafting
    ready -- "confirmed and submitted" --> appwait
    appwait -- "invited to talk" --> tosched
    tosched -- "time agreed" --> scheduled
    scheduled -- "round held" --> awaiting
    awaiting -- "another round" --> tosched
    awaiting -- "offer made" --> todecide
    todecide -- "accepted" --> accepted(["accepted"])

    classDef skill fill:#dbeafe,stroke:#2563eb,color:#0f172a
    classDef person fill:#ffedd5,stroke:#ea580c,color:#0f172a
    classDef wait fill:#f1f5f9,stroke:#64748b,color:#0f172a,stroke-dasharray: 4 3
    class captured,drafting skill
    class toconfirm,needs,ready,tosched,todecide person
    class appwait,scheduled,awaiting wait
```

**How to read it.** Each outer frame is one stage from layer 2, and the boxes inside it are that stage's steps. A job's position is the pair *stage · step*, which is the first line of every box and is stored in two tracker columns. The second line names the step's owner, and the colour repeats it:

| Colour | Owner | Meaning | What the assistant does |
|---|---|---|---|
| Blue | **Skill** | Work the assistant can do alone | Does it, attended or unattended |
| Orange | **Person** | A confirmation, or something only the person can supply | Attended: asks. Unattended: keeps one inbox item open for it, which the person can answer in the conversation or on the dashboard |
| Grey, dashed | **Waiting** | A reply from the employer, or a date | Checks whether it has arrived. When the check-by date passes, it acts as the stage spec says |

Every step has exactly one owner, so there is never a doubt about who moves next. Exits to `closed` are left off this diagram to keep it readable; they are the reasons listed under layer 2.

| Stage · step | Owner | Leaves when |
|---|---|---|
| `lead · captured` | Skill | the skill scores it, in the same pass that read it |
| `shortlisted · to-confirm` | Person (C1) | the person confirms or skips the match |
| `preparing · drafting` | Skill | the documents are drafted and the form is filled in, or a question needs the person |
| `preparing · needs-input` | Person | the person supplies the missing answer |
| `preparing · ready` | Person (C2) | the person confirms the application or asks for changes |
| `applied · waiting` | Waiting | a reply arrives, or the check-by date passes. What happens then depends on whether a conversation with a person has started |
| `interviewing · to-schedule` | Person (C3) | the person confirms the reply that agrees a time |
| `interviewing · scheduled` | Waiting | the round has taken place |
| `interviewing · awaiting-result` | Waiting | the employer answers: another round, an offer, or a no |
| `offer · to-decide` | Person (C4) | the person accepts, declines or withdraws |

While a job is at `interviewing`, the person can ask for an interview brief at any time, on the dashboard or in the chat. That is a request, not a step: it does not move the job.

Each stage's steps are defined in its own spec under [stages/](stages/). Only [lead](stages/01-lead.md) is written so far; the rest of this diagram and table is the working outline.

---

## Rules that hold on every layer

**1. Skills do the work and keep the record.** Finding, scoring, shortlisting, drafting, filling in forms, noticing replies and updating the tracker need no approval. When a skill records a fact on its own (a rejection, an interview invitation), it is listed in the next briefing so the person can correct it.

**2. Four things need the person's confirmation**, each time, after seeing exactly what will happen. C1, C2 and C3 can be given in the conversation or on the dashboard, by an explicit click that the person then sends; C4 is given in the conversation. A confirmation counts only for the version of the content it was given on, and an item left undecided is never treated as confirmed.

| # | Confirmation | Effect |
|---|---|---|
| C1 | **Match** — yes, apply to this job | `shortlisted` → `preparing` |
| C2 | **Submit** — this application, with these documents and answers | `preparing` → `applied` |
| C3 | **Send** — this message, with this text, on this channel | a reply or follow-up goes out |
| C4 | **Offer** — accept, decline, or withdraw from a process | `offer` → `accepted`, or → `closed · withdrawn` |

**3. Layers 0 and 1 belong to the person.** Setup pieces, and pausing, resuming or finishing the search, change only when the person says so.

**4. Some things only the person does**, and skills stop and hand over when they meet one: signing in, creating an account, entering a password or a verification code, passing a CAPTCHA, typing a government ID or bank detail, signing a legal document.

## How to proceed in any scenario

```mermaid
flowchart TD
    start(["A conversation or a routine run starts"]) --> qr{"Requirements<br/>Desktop app and extension?"}
    qr -- "no" --> ar["Say which one is missing and how to get it.<br/>Routine run: leave one problem item and stop"]
    qr -- "yes" --> q0{"Layer 0<br/>Onboarded?"}
    q0 -- "no, person present" --> a0["Do the request if the state allows it,<br/>otherwise offer the missing setup step"]
    q0 -- "no, routine run" --> b0["Leave one question item and stop"]
    q0 -- "yes" --> q1{"Layer 1<br/>Search active?"}
    q1 -- "no" --> a1["Say so, and do only what<br/>paused or finished allows"]
    q1 -- "yes" --> q2{"Layer 2<br/>About one job?"}
    q2 -- "yes" --> q3{"Layer 3<br/>Who owns its step?"}
    q2 -- "no" --> all["Person present: brief them.<br/>Routine run: take every open job in turn"]
    all --> q3
    q3 -- "Skill" --> ds["Do the work"]
    q3 -- "Person" --> dp["Person present: ask.<br/>Routine run: keep one inbox item open"]
    q3 -- "Waiting" --> dw["Check for the reply or the date"]
```

**How to read it.** The requirements come first, then one question per layer, top to bottom. The path stops at the first layer that settles the request, and it is the same path whether the person is in the conversation or a routine is running unattended; only the wording of the last box changes.

**When the person starts a conversation:**

1. **Requirements.** Check the desktop app can reach the workspace folder and the browser extension is connected. If not, say so before anything else.
   Then read `decisions.csv`, the state last sent from the dashboard: carry out the explicit match decisions, list any approved applications and replies and offer to go ahead with them (an application is filled in first and submitted after one more yes), and leave everything marked undecided alone.
2. **Layer 0.** Read `setup.md`. If `new` or `onboarding`, check the request against "What each state allows"; do it if allowed, otherwise offer the missing setup step.
3. **Layer 1.** Read the search state. If `paused` or `finished`, say so and offer what that state allows.
4. **Layer 2 and 3.** If the person asked about one job, look up its *stage · step* and act from there. Otherwise brief them: what changed since last time, what needs their confirmation, what is ready to work on.

**When a routine starts a run:**

1. **Requirements.** The extension is not connected: leave one `problem` item and stop.
   Then read `decisions.csv`, the state last sent from the dashboard, and carry out the explicit match decisions. Items marked undecided are left alone. Approved applications and replies wait for the person, unless they have switched on unattended sending.
2. **Layer 0.** Not `onboarded`: leave one `question` item and stop.
3. **Layer 1.** Not `active`: run only what that state allows.
4. **Layer 3.** For every job at a skill-owned step, do the work. For every job at a person-owned step, make sure it has one open inbox item. For every waiting job, check for the reply or the date.
5. Log the run with its stats.
