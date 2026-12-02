# Interviews

When a message is about an interview, its details go into `jobs/<id>/interviews.md`, one block per round. The dashboard's Interviews section and the interview brief are both built from this file.

## Layout

```markdown
# Interviews · litware-senior-pm-growth

## v-0001 · round 1
- status: held
- when: 2026-12-03 15:00 to 15:30, Berlin time
- format: phone call, 30 minutes
- with: Dana Whitfield, recruiter
- where: they call +49 30 5550 0142
- to prepare: Not stated
- from: m-0002, Dana Whitfield, 2026-12-01
- version: 1
- brief: none

## v-0002 · round 2
- status: scheduled
- when: 2026-12-10 10:00 to 10:45, Berlin time
- as written: "Thursday 10 December, 10:00 CET, 45 minutes"
- format: video call, 45 minutes
- with: Priya Raman, Head of Product; Tom Becker, Engineering Manager
- where: https://meet.example/litware-pm-2
- to prepare: a ten-minute walk through a product you launched
- from: m-0005, Dana Whitfield, 2026-12-07
- version: 2
- changed: 2026-12-08, moved from 09:00 to 10:00 (m-0006)
- brief: none
```

- **Round ids** count up within the job: `v-0001`, `v-0002`. The round number is how the employer counts, where they say; otherwise it is the order.
- **`status`** is `proposed` (times offered, none agreed), `scheduled`, `held` or `cancelled`.
- **`version`** goes up whenever a detail changes, and `changed` says what and when. Settling on one of several offered times is such a change, and so is the employer's confirmation when it brings a link, a person or a time that was not there before. A brief written for an earlier version is out of date.
- **`brief`** is `none`; `requested 2026-12-08` when the person has asked for one that is not written yet; or the date one was written and the round's version at the time, as in `2026-12-08, for version 2`. `../../job-interview-prep/SKILL.md` sets it. It is out of date when the round's version is now higher.

## What to take, and from where

| Detail | Taken from |
|---|---|
| When, and in which time zone | The message's text, or the calendar invitation shown with it |
| Format and length | As written: video call, phone call, on site |
| Who with | Names and roles as the message gives them |
| Where | The link or the address |
| What they asked for | Anything the person is told to prepare or bring |
| Which message | Its id, sender and date, so the person can check it |

## Rules

- **Only what the message says.** A detail it does not give is written "Not stated". Do not look up an interviewer, guess a length, or work out an address.
- **Keep the time as written**, on the `as written` line, whenever you had to interpret it. Convert it to the person's own time only when the message names a time zone or the calendar invitation carries one; otherwise write the time as given and "time zone not stated".
- **A proposed time is not a scheduled one.** While times are only offered, `status` is `proposed`, `when` lists the options, and the tracker's `interview_at` stays empty. The round becomes `scheduled` when the employer confirms a time, sends a calendar invitation for it, or the person's approved reply accepting a slot has gone out. In that last case write `- when:` with "as you accepted; not yet confirmed by them", and once they confirm, "confirmed by <name>".
- **A later message wins.** A new time, link or interviewer updates the round and raises its version. Tell the person what changed, in the closing message and the briefing.
- **A cancellation** sets `status: cancelled` and clears `interview_at`. The job's step follows what they say next, as `reading-messages.md` describes.
- **When the time has passed**, the next reply check, scheduled or in a conversation, marks the round `held` and moves the job to `interviewing · awaiting-result`. It is an assumption, and the round's `changed` line says so, as in `marked held 2026-12-11, because its time had passed`: if the person says it did not happen, put it back, and if they say it did, the line becomes `held, as you said on 2026-12-14`. The tracker's `round` stays, `interview_at` is emptied, and `last_event_on` is the day of the interview, not the day of the run. The job's log line is dated the day of the interview too, and says when it was marked. A round found still marked `scheduled` after its time, whatever the tracker says, is put right the same way. A change of status alone does not raise the round's version; a changed detail does.
- **Arranged some other way**, by phone for example: record what the person tells you in the same block, with `- from: told by you, 2026-12-08`. A time they give is in their own time unless they say otherwise.
- **An offer or a rejection is a round's result.** From then on the tracker's `round` and `interview_at` are empty.
- **The tracker's `round`** holds the number of the round under way, from the moment it is proposed until its result is known. **`interview_at`** holds its time only while it is scheduled, and is empty before a time is fixed and after the round is held.
- **Do not answer a calendar invitation.** Accepting it sends a reply. If the employer needs an answer, it is a drafted reply for the person to approve, or they press it themselves.
