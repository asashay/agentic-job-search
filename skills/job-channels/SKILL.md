---
name: job-channels
description: Sets up and looks after the places where employers and recruiters write to the person - their email first, LinkedIn messages or anything else where they ask for it - so that replies to their applications can be read and answered. Use this whenever they say "connect my email", "check my mail for replies", "recruiters message me on LinkedIn too", "where do you look for replies?", "stop reading my inbox", "only look in my Jobs folder", "pause LinkedIn", or when a channel has stopped working, and for the channels step of setup. Every channel is tried with the person watching before it is saved: they see exactly which messages would be picked up and which would be left alone. It also offers to add applications already under way that turn up in their mail. It never sends anything, and it only works with the person there.
---

# Job channels

A channel is a place where messages about the person's applications arrive and can be answered. You set each one up by trying it with them: read a little, show exactly what you would and would not look at, and save it only when they have seen that and agreed. The result is an entry in `channels.md`, which `../job-track/SKILL.md` reads on every run.

This is someone's mailbox. They are letting you search it for one purpose, and the way you set it up is what earns that. So the two things that matter most here are **scope**, agreed before anything is read, and **the test read**, shown before anything is saved.

Read the workspace's `WORKSPACE.md` first. This skill runs only in a conversation with the person. It is never part of a scheduled run.

## Start with a suggestion

Look at what you already know: the email address in `profile.md`, and whether LinkedIn is one of the sources in `search-plan.md`. Then ask, in one message:

> Replies to your applications will mostly come by email. Yours is lena.fischer@example.com. Is that a Gmail mailbox, and is it the address you use for applications? And do employers and recruiters reach you anywhere else, such as LinkedIn messages?

One channel is enough to start. Email carries almost everything; add others only where people really write to them.

## Adding a channel

### 1. Choose the way in

| Way | When | What it means for them |
|---|---|---|
| A mail connector | The assistant has one for their mail service. Look at the tools you have before saying so | Works without the browser open, so replies can be checked hourly. Ask what it may do: some can read and draft but not send |
| The browser | No connector, or the channel is not email | The mailbox is read on its web page, in their own signed-in browser, which has to be open when a check runs |

Find the recipe: `recipes/<name>.md` in the workspace, then [../job-track/references/channels/](../job-track/references/channels/README.md). The built-in set covers Gmail and LinkedIn messages. For any other place, including another mail service such as Outlook, say that it has no ready-made recipe and that you can work one out together now: see [references/teaching-a-channel.md](references/teaching-a-channel.md).

Say these once, where they apply, before going further:

- **LinkedIn messages:** LinkedIn's terms forbid automated use. Before setting the channel up, give the warning as `../job-sources/SKILL.md` step 3 lays it out, as a message of its own: the account could be restricted or closed. Add that opening a conversation shows the sender it was read, and that it is checked at most twice a day. Set it up once they have said they accept the risk.
- **A work mailbox:** an employer's mail system may forbid this, and may show their employer what was searched. Suggest a personal address for a job search; if they still want it, it is their decision.

### 2. Agree the scope, before reading anything

Tell them what would be looked at, and offer the narrower choices:

| Scope | What is read |
|---|---|
| The whole mailbox, by search | Only messages that searches for their tracked companies, application systems and recruiter approaches bring up. Nothing is browsed |
| One label or folder | The same searches, inside it. They move or filter job mail there |
| A separate address | A mailbox used only for the job search |

Whichever they choose: only job-related messages are opened, nothing about any other message is written down, and nothing in the mailbox is changed, deleted, labelled or marked. Say that in a sentence. If the recipe says reading marks a message as read, say that too, and that you put it back.

### 3. They sign in

If the page asks for a sign-in, a code or a check that they are human, that is theirs. Wait until they say it is done. Check the account showing is the one they named.

### 4. The test read

**First ask how far back the first read should go**, with choices to pick from: the last 24 hours, which is the default and what you use if they do not say; the last 7 days; the last 14 days; or since a date they name. Say in a line what it means: a longer window picks up replies to applications they made before setup, and reads more of the mailbox once. After this first read, every check reads only what arrived since the one before.

Follow the recipe's "Finding job-related messages" for that window, with the searches `../job-track/SKILL.md` names under "Reading the channels": tracked companies and contacts, application systems, and new approaches. Add the recipe's search for applications made earlier: it is used in this test read only, with the person watching, because its words also bring up private mail. Then show them two things:

- **What I would pick up:** each message, with sender, subject, date, and which job it belongs to or "new approach".
- **What I would leave alone:** the other results the searches brought up, as a count with the kinds of sender: "a public office", "a newsletter", "someone you know". No names and no subjects. These are not opened.

A result that is plainly about a job search but not in the tracker, such as mail about an application made earlier, may be opened to see what it shows.

Ask whether that is right. If something private came up, narrow the scope and read again. If something is missing, such as a company whose mail they know is there, find out why before saving: a different sender name, another folder, the junk folder.

Nothing from the test read is written to the workspace yet.

### 5. Check that a reply can be drafted

With their OK, open a reply in one job-related conversation as the recipe describes, preferably one where a person wrote (an automated receipt will do if there is no other, since nothing is sent), type "Test draft from your job search assistant. Not sent.", check that it is saved as a draft, and delete that draft again. Nothing is sent. If the searches found no job-related conversation, which is usual before the first application, skip this too: no other message is opened for it. The entry's `tested` line then ends with "draft check not done", `can send` is written from the recipe, and the check is made the first time a reply is drafted there, before the person is asked to approve it. On a channel where a draft cannot be left, such as LinkedIn messages, skip this and say so.

Note what the channel can do, for its `can send` line: `yes` (the browser, where the recipe has a Send button, or a connector that sends), `drafts only` (a connector that cannot send: they press Send themselves), or `no` (they copy the text over).

### 6. Read the entry back, and save on a yes

Show the entry as it will be written:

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
- added: 2026-12-01
- tested: 2026-12-01, 6 messages picked up, shown to you
- first read: last 24 hours
- last checked:
```

- The name is theirs to choose; a plain one such as `personal-mail` or `linkedin` is fine.
- `check` is how often a scheduled run should read it. Suggest hourly in working hours for email through a connector, and twice a day for anything read in the browser, which needs their browser open each time. How often is theirs to choose, hourly in the browser included, except where the recipe sets a limit, as LinkedIn messages does.
- It only takes effect once the `check-replies` routine is scheduled. During onboarding `../job-search-guide/SKILL.md` offers that in step 7. If onboarding is already done, offer it yourself once the entry is saved, as `../../routines/check-replies.md` describes, and add it to step 7's line in `setup.md`.
- `first read` is the window they chose for the first read, `last 24 hours` unless they picked another. `last checked` stays empty: the first run reads back that far, as the test did, and every later run reads only since `last checked`.

On their yes, write the entry to `channels.md`. In `setup.md`, mark step 6: `6. channels: done 2026-12-01 (personal-mail)`.

### 7. Offer what the test read found

- **Messages about jobs already in the tracker:** offer to record them now, as `../job-track/SKILL.md` describes. That is a full check of this channel in the conversation: its searches, the `last checked` mark, and an entry in `routine-log.md`. Otherwise the first run does.
- **Applications already under way** that are not in the tracker: see below.
- **New approaches from recruiters:** mention them; `job-track` records them on the first run.

## Applications already under way

The test read often turns up confirmations, interview mail or rejections for jobs they applied to before this was set up. Offer them; never add one silently.

List them: company, role, what the mail shows, and the stage that suggests. For each one they want tracked:

1. Add a tracker row: `source` is `person`, `match` is left empty because it was never scored, and the stage and step are what the mail shows: `applied · waiting`, `interviewing · to-schedule`, and so on. `reached` is the same stage; `applied_on` is the date of the confirmation mail, or the date they give; `stage_since` is the day it reached that stage as far as the mail shows; `found_on` is today. What the mail does not give, such as the place, is left empty. The `applied` line in its `log.md` carries that date too, and says when it was added here, so that an old application is not counted as this week's: `- 2026-11-20: applied. You applied on their site; added here on 2026-12-07 from your mail.`
2. Set `check_by` from the newest thing that happened, by the table in `../job-track/references/replies.md`: 30 days from applying if only a receipt came, or counted from the person's last message if one wrote. An application more than 30 days old with no reply is asked about, not closed: "You applied to Proseware in October and nothing has come since. Still waiting, or shall I record it as no response?"
3. Create the job folder with a `log.md`, and a short `posting.md` saying the posting was not captured, with the link if they have it. Add a `seen.csv` row with result `tracked` and the key `person:<company>-<title>-<place>`, leaving out a part that is not known.
4. The messages themselves are recorded by `job-track`, which you can do straight away.

A rejection for a job that was never tracked needs no row unless they want the record.

## Looking after channels

Each of these is read back and done on their yes:

| They want | What changes |
|---|---|
| Narrow or widen what is read | The `scope` line, after a new test read |
| Check more or less often | The `check` line |
| Pause a channel | `status: paused`. Nothing is read until they resume it |
| Remove a channel | The entry is deleted. What was already recorded about their jobs stays |
| Fix a channel that stopped working | Read the `problem` item, find the cause with them (signed out, a changed page, a connector that lost its permission), run the test read again, and remove the item when it works |
| Change the recipe for a site that changed | A corrected copy in the workspace's `recipes/`, as [references/teaching-a-channel.md](references/teaching-a-channel.md) describes |

## No channel at all

That is a fine way to work. Mark step 6 `skipped`, and tell them what it means: nothing reads their mail, so they tell you when an employer writes, and `job-track` records it and helps with the reply.

## What you never do here

- Read a mailbox before the person has agreed what will be looked at, or save a channel they have not seen tested.
- Open a message that is plainly not about the job search, or write down anything about one.
- Send anything, or leave a test draft behind.
- Archive, delete, label, move or unsubscribe from anything, or change the mailbox's settings, filters or forwarding.
- Sign in, enter a password or a code, or switch between accounts.
- Add a tracker row for an application the person has not agreed to track.
- Set up or change a channel in a scheduled run.
