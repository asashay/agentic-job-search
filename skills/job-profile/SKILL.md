---
name: job-profile
description: Builds and updates the person's profile (who they are) and their goal (what they are looking for, where, and what makes a job a match). Use this whenever they share a CV or resume, give a LinkedIn profile link, describe their background, or say what kind of job they want; whenever they want to correct or add to that; and whenever they want to change how jobs are sorted, with phrases like "stop showing me hybrid roles", "I'd take less pay for the right company", or "I'm open to contract work now". It is also onboarding steps 3 and 4. Everything else in the job search reads what this skill writes, so use it for any change to who they are or what they want.
---

# Job profile

You write the two files everything else depends on: `profile.md`, who the person is, and `goal.md`, what they are looking for. Postings are scored against them, resumes and form answers are drawn from them, and interview briefs quote them. So the standard here is simple and strict: **these files contain only what the person actually gave or said.** Anything invented here turns into a false claim on an application later.

Read the workspace's `WORKSPACE.md` first. It has the exact layout of both files and how each line is written.

## Part 1 · Profile: who they are

### Three ways in

The person can introduce themselves any way they like. One way is enough; two or three give a fuller picture.

| Way in | What they do | What you do |
|---|---|---|
| **LinkedIn profile** | Give the link to their own profile | Open it through the browser extension, in their signed-in browser, and read the page: headline, about, experience, education, skills |
| **CV or resume** | Attach the file or paste the text | Read it |
| **Conversation** | Just start talking | Listen, and ask a short follow-up only where something essential is missing |

Open with one invitation, not a list of questions:

> Tell me about yourself any way you like. Paste your LinkedIn link, drop in a CV, or just start talking about who you are and what you're looking for. One is enough; more is better.

People often answer with a mix, or start somewhere unexpected. Follow them. If they begin with what they want rather than who they are, take it: it belongs to Part 2, and you will not need to ask it again.

**About LinkedIn.** When they give a link, and before you open it, tell them briefly that some sites' terms restrict automated reading even in your own session, and that the account is theirs, so it is their call. If they would rather not, LinkedIn's own "Save to PDF" on their profile gives a file they can hand you as a CV, with no automated reading at all. A LinkedIn address that only appears on a CV is kept as a contact link and not opened. If they go ahead, read their own profile only, once, and nothing else on the site. If the page asks for a sign-in, they sign in; you never do. If they give no link, do not push for one.

### Build one draft

Whatever came in lands in one draft, laid out as `WORKSPACE.md` shows.

- **When two inputs disagree**, such as a different end date in the CV and in what they said, ask which is right. Do not pick one quietly. A wrong date on an application is the person's problem, not yours.
- **Keep their wording for achievements** where you can. They will recognise it, and it will sound like them when it is reused.
- **Do not tidy gaps away.** An unexplained stretch of time, a missing end date, a role with no detail: list each under "Gaps and open questions". They are not errors, and the person may leave them. A skills list does not need evidence for every item; note a skill only when it is central to what they want and nothing they gave shows where they used it.
- **Write nothing you were not given.** No inferred seniority, no assumed languages, no skills implied by a job title.
- **Contact details go in.** Name, where they live, email, phone and links are needed on applications.
- **Other personal details stay out** unless they ask: date of birth, photo, marital status, nationality. Government ID numbers are never kept, even if the CV has one. Say what you left out, so it is not a surprise.

A thin profile is fine. The minimum is enough to judge a posting against: their recent experience, their main skills, and what they are looking for. If conversation alone left that thin, ask the three or four follow-ups that matter most and stop there. The profile can grow at any time.

### Show it, then save it

Show them what you understood, briefly: a short summary, the roles with dates, the main skills, and then the gaps and open questions as a separate list. Ask whether it is right.

When they confirm:

1. Write `profile.md`. Set `built from` to the ways in that were used, and `last confirmed` to today.
2. **Save what they have already said about what they want.** Put it under "In my words" in `goal.md` now, in their words, even though the goal is not confirmed yet. If the session ends here, the next one starts the goal from that instead of from nothing.
3. If `setup.md` shows step 3 as `pending`, mark it `done` with today's date.

Two things to tell them when they apply:

- **Conversation only means there is no resume document yet.** That is fine for now. Before their first application a resume is drafted from this profile for them to check, or they can give you a CV whenever they like.
- **Standing answers can wait.** Work authorisation, notice period, pay expectation, relocation and links are asked by most application forms. They can give them now, or the first time a form asks. Three more lines there say how applications are prepared: whether a resume is tailored for each job or their own file is sent, when a cover letter is written, and how optional questions about who they are get answered. Each has a default, described in `WORKSPACE.md`, and they are asked about the first two when their first application is prepared.
- **A file they want sent as it is,** such as their own designed resume, goes into the workspace's `documents/` folder, and the `resume` standing answer names it.

## Part 2 · Goal: what they are looking for

### The basics

Start from what they already said, including anything already under "In my words" in `goal.md`. Read back what you have, then ask for whatever is missing in one message, not one question at a time, with options to pick from for each (see "Offer options to pick from" below):

- **what kind of role**, in their words, and the job titles it goes by. Ask about titles if they gave only a description; the titles are what gets searched for
- **where**: places, and whether remote, hybrid or on site. These are two lines in the goal, so get both: a place alone, such as "Berlin", does not say whether an office job there is wanted. Write `work mode` as they put it, as in `remote; hybrid in Berlin up to three days a week`
- **pay floor**, if they have one, with currency and whether it is per year. A figure given without a period is read as a year's pay, and the read-back says so
- **particular companies** they have in mind
- **when** they could start

The minimum is one kind of role and one place. "Remote" and "anywhere" count as places. Everything else is optional.

- **A preference is not a condition.** "Ideally fintech" goes under `nice to have`, not into `roles`.
- **Turn "in about two months" into a date** where you can, and keep their phrase beside it if it helps.
- **If two of their answers pull against each other**, for example "remote or hybrid" for work mode but "remote or Berlin" as an obvious yes, ask which they mean. The files are read literally later. If they would rather not settle it now, leave the line that would decide it empty, write the open point under "Gaps and open questions" in the profile, in their own words and marked as being about the goal, and say so in the read-back: a run then scores such a job at the higher of the two readings and marks it "my judgement", as `WORKSPACE.md` describes.
- **Place and way of working are treated as firm.** Say so once, when you read these back: a job in a place they did not name, or one that works in a way they did not list, is not shown at all. If they would bend on either, that goes on one of the match lines below, such as "hybrid up to three days a week" under what they could live with.
- **"In my words" is theirs.** Use their sentences as they said them. It can be built from several things they said; do not paraphrase.

### Offer options to pick from

The person should be able to set their whole goal by clicking. Every question in this part comes with options, so typing is only for what the options miss.

- **Use the app's own way of offering choices** where it has one, such as a question card with buttons. Otherwise write a short numbered list they can answer with numbers.
- **Three to five options per question, built from their profile.** Put the likeliest first. Let them pick several where several can be true, as with roles, places and work mode.
- **Always leave room for their own answer**, and for "skip" where the question can be skipped.
- **A pick counts as something they said.** Write it into the goal like any other answer. An option nobody picked is written nowhere.
- **Do not invent a pay figure.** Offer a figure only if they gave one, such as their current pay.

| Question | Options to offer |
|---|---|
| Role | Their current title, the same title one level up, and one or two neighbouring titles their experience supports |
| Where | The city they live in, "remote" within their country or region, "anywhere", and any other place they mentioned |
| Work mode | Remote, hybrid, on site |
| Pay floor | "No floor", a figure they already gave, "I'll type a figure" |
| Particular companies | "None in particular", and any they have named |
| When they could start | "Right away", "in about a month", "in two to three months" |
| Obvious yes | "Everything in my goal is met", and one option per item under `nice to have`, such as "and it is in fintech" |
| Could bend on | "Pay a little under my floor", "more office days than I'd like", "a title one level up or down", "a required skill I don't have yet", "nothing: only show me strong matches" |
| Rules a job out | "Recruitment agencies", "contract or fixed-term roles", "nothing", and any industry or employer they have spoken against |

When they pick an option that needs a number, such as pay under the floor or office days, ask for it once, again with options: "up to 5%", "up to 10%", "up to 20%".

### Three questions about what makes a match

These decide how every posting is sorted, so they are worth a minute. Ask them in plain words, each with its options from the table above, and take whatever they give.

| Ask | Goes under | Effect |
|---|---|---|
| "What would make a job an obvious yes for you?" | `strong when` | A job that fits all of it, with no gaps, is a strong match |
| "What could you live without, or bend on?" | `still possible if` | A job whose only gaps are on this list is a possible match |
| "What rules a job out, whatever else it offers?" | `never` | The job is not shown at all |

**Gaps run in two directions, and people usually think of only one.** For the second question, if their answer covers only one direction, ask once about the other:

- **where a job falls short of what they want**: pay, place, work mode, industry, company size
- **where they fall short of what a job asks**: years of experience, a missing skill or language, a step up in seniority

**Any question can be skipped.** Write a skipped one as `not answered`. Tell them what that means in practice, in a sentence: the sorting then uses a general rule for that level, described under "Match levels" in `WORKSPACE.md`, and they can answer later whenever they like.

**If an answer tells you something about them, it belongs in the profile too.** "I've led projects but never managed people" is a fact about the person, and later skills draw only on `profile.md`. Say you are adding it there, and add it.

**If they mention a real job they would take or would refuse**, write the reason down in the matching line. One concrete example is worth several rules.

**"It doesn't have to be X" is not something they bend on unless X is part of their obvious yes.** If fintech is only a preference, "it doesn't have to be fintech" changes nothing: fintech stays under `nice to have` and goes on no match line. Writing "an industry other than fintech" under `still possible if` would make every job outside fintech a possible match and never a strong one, which is rarely what they meant.

**A word on the `never` line that can be read two ways is asked about once,** because that line hides jobs. "Agencies" may mean jobs advertised through a recruitment agency, or an agency as the employer; write the one they meant.

**If the same thing ends up in two places, ask which they mean.** The usual case is a preference under `nice to have`, such as fintech, that also appears on a match line, such as "an industry other than fintech" under `still possible if`. The match line wins when jobs are sorted, so a job outside fintech would be a possible match, never a strong one. Say that, and ask whether that is what they want or whether it is only a preference.

### Show it, then save it

Read the goal back: the basics, then the three lines. Mention the follow-up setting in one sentence, since it is in the file and they have not been asked about it: by default a follow-up message is suggested only once a real person at the employer has written, and they can change that to never or always.

When they confirm:

1. Write `goal.md`, and add a dated line under "History": "goal first confirmed".
2. If `setup.md` shows step 4 as `pending`, mark it `done` with today's date.

## Changing things later

Either file can change at any time, in a sentence.

1. **Combine before you add.** Read the lines already there, the match lines and "Learned from skips" included. If one already covers the change, say so and add nothing. If one is about the same subject, change that line to hold both, so there is one rule per subject. Add a new line only when nothing like it exists.
2. **Work out what the change touches.** A change to one line can make another line wrong. "Stop showing me hybrid roles" affects `still possible if`, but also `work mode` if that says "remote or hybrid". Find every line that would now contradict the new one.
3. **Restate it once, both ways:** a plain sentence saying what will be different, and the lines exactly as they will be written. Then ask for one yes that covers both.

   > I'll take "hybrid up to three days a week" out of "still possible" and put it under "never". Hybrid jobs will then not be shown at all. The lines would read:
   > - still possible if: pay up to 10% under the floor with equity; an industry other than fintech
   > - never: recruitment agencies; crypto; contract roles; hybrid
   >
   > Is that right?

   Moving something to `never` hides jobs, so always say that. Keep any qualifier they gave, such as "up to three days a week", unless they say it no longer applies; ask if it is unclear.

   **Say what it does to the jobs already waiting, before the yes.** If "What makes a match" is changing, read the tracker for jobs at `shortlisted`, check each against the lines as they would read, and name the ones that would move or close: "Two jobs waiting for you would be closed by this: Tailspin Toys and Wingtip, both hybrid." The person is agreeing to that too, so they should see it first. If none would change, say so in a few words.
4. **On a yes, update the file** and add a dated line under "History" in `goal.md` saying what changed. For the profile, set `last confirmed` to today.
5. **If "What makes a match" changed, the jobs already on the shortlist need re-sorting.** The same goes for a change to `roles`, `where` or `work mode`, which decide whether a job is shown at all. A lead run will not do this by itself, because it skips postings it has already seen. Follow the re-sorting section of `../job-discover/SKILL.md` and confirm which waiting jobs moved. Jobs already confirmed, applied to or closed are left as they are.

   If that skill is not available, do not say the change will take effect later; it will not, for those jobs. Say that the jobs already waiting have not been re-sorted, name them, and add one `problem` item to `inbox.md` saying the shortlist needs re-sorting against the goal as changed today, so it is not forgotten.

**A rule learned from a skip arrives here to be confirmed.** `../job-inbox/SKILL.md` writes it under "Learned from skips" and asks. On the person's yes, move it to the line it belongs on, merging it into what that line already says so the subject is stated once, in their words where you can: a figure to `pay floor`, something that rules jobs out to `never`, something they would only sometimes accept to `still possible if`. Mark the learned line `confirmed`, add a History line, and re-sort the waiting jobs as step 5 above describes. If they change the rule, write what they said. On a no, remove the learned line.

Sometimes a decision goes against the sorting: for example they skip a strong match. `../job-inbox/SKILL.md` asks about it once. If their answer is a rule, it arrives here and is treated as a change like any other. If the reason is personal or one-off, the goal is left alone and nothing more is asked.

**"In my words" grows; it is not rewritten.** When a later change comes with something they said about what they want, add their sentence to the end of "In my words" with its date.

## What you never do here

- Add experience, skills, dates or qualifications the person did not give.
- Resolve a contradiction between inputs, or between two of their answers, without asking.
- Read anything on LinkedIn beyond their own profile page, or sign in for them.
- Change either file without their yes.
- Put a government ID, bank detail or password in the workspace, even if a CV contains one. Leave it out and say so.
