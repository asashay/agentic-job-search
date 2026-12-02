# Reading and recording messages

How to tell which job a message is about, what kind of message it is, and how it is written down.

## Which job is it about?

Try these in order and stop at the first that settles it:

1. **The same conversation.** Its key matches the thread of a message already in a job's `messages.md`.
2. **The sender.** Their address is a tracker `contact`, or its domain belongs to a tracked company.
3. **The subject or text names the company and the role**, as mail from application systems does: "Your application to Acme: Senior Product Manager, Payments".
4. **The company only**, and there is one live job there.

If it fits two jobs at the same company and nothing says which, or it names a company that is not in the tracker but reads like a reply to an application, do not guess. Keep the message with a `question` item: "Northwind wrote about 'your application'. Which job is this?" It is recorded under the job once they say.

A message from a recruitment agency about a client's job belongs to that job. The agency's recruiter is the `contact`.

## What kind is it?

| Kind | How to tell | What it does |
|---|---|---|
| `receipt` | Sent by a system or a no-reply address, straight after applying: "we have received your application" | Recorded. It does not count as a person writing. If the job has a `submit tried` line, this is the confirmation it was waiting for: record the job as applied, as `../../job-apply/SKILL.md` describes under "It arrived", and say so in the closing message |
| `message` | A person writes: a question, a request for a time to talk, for documents, for a pay expectation, news about next steps, or only that they are still reviewing | `channel` and `contact` are filled. A reply is drafted if one is expected. `check_by` is set as `replies.md` describes |
| `interview invitation` | They ask to talk, offer times, or send a booking link or a calendar invitation | The stage becomes `interviewing`. The step is `to-schedule` if a time still has to be agreed, `scheduled` if it is fixed. A round is added to `interviews.md` |
| `interview update` | A confirmation, a new time, a new link, a cancellation, a change of who attends | The round is updated; its version goes up. A cancellation with no new time puts the job back at `to-schedule` if they ask for times, or leaves it at `awaiting-result` if they say they will be in touch |
| `task` | A test, a case study, a form or a video recording to complete, with or without a deadline | Recorded. A `question` item says what is asked and by when. It is theirs to do |
| `rejection` | They plainly say the application is not going further, whoever sent it: a person, a system or a no-reply address | `closed · rejected`. Open `reply` items and drafts for the job are dropped, with a log line. An interview round still ahead is marked cancelled |
| `offer` | They offer the job, in the message or an attachment | `offer · to-decide`, and one `offer` item with what is offered, as written: pay, start date, deadline to answer. Nothing is drafted |
| `approach` | A recruiter or an employer writes about a job that is not in the tracker | A new job: see below |
| `other` | About the job, sent by a system, and none of the above: a newsletter from their applicant account, an automated "we are still reviewing" | Recorded. `last_event_on` only |

**When it is not plain, it is not a fact.** These are recorded as `message`, change nothing, and get a `question` item:

- "We have filled this position, but would like to keep in touch about others."
- A reply that could be a rejection of one role and an invitation to another.
- A message in a language you cannot read with certainty.
- Anything that looks like it may not be from who it says: a request for bank details, a fee, an ID document, or to move to another messaging app. Say that it looks like a scam and why. Never answer it. It is kept under the job it names, with `- note: may not be from <company>` among its lines, and the tracker row is left exactly as it was: no `channel`, no `contact`, no `last_event_on`, no `check_by`.

## Writing it down

Every message about a job is recorded once, in `jobs/<id>/messages.md`, oldest first:

```markdown
# Messages · acme-senior-pm-payments

## m-0001 · in · 2026-12-08 14:10 · personal-mail
- from: Dana Whitfield <dana.whitfield@acme.example>, recruiter at Acme
- subject: Interview next week
- kind: interview invitation
- key: email-gmail:18c2f0a1:18c30b7e
- recorded: 2026-12-08 15:02

Hi Lena, thanks for applying. Could you do a first call on Thursday at 10:00 or Friday at 14:00? It would be 30 minutes by video with me.

## m-0002 · draft · reply to m-0001
- version: 1
- to: Dana Whitfield <dana.whitfield@acme.example>
- goes out on: personal-mail, in the same conversation
- drafted: 2026-12-08

Hi Dana, Thursday at 10:00 works for me. Could you send the link for the call? Thank you.
```

- **Ids** count up within the job: `m-0001`, `m-0002`. An id is never used again, so a removed draft leaves a gap.
- **The heading** says which way it went: `in`, `draft`, `out`, or `told by you` for something the person reported.
- **The text** is the message as received, without quoted earlier messages, signatures, legal footers or tracking links. Keep it whole otherwise; the dashboard shows it beside the draft that answers it.
- **Attachments and links** are named on a line of their own: `- attached: Offer letter.pdf (not opened)`. They are not downloaded or followed in a scheduled run.
- **The key** is the one the recipe describes. It is how a later run knows this message has been read.
- When a draft is sent, its heading becomes `## m-0002 · out · 2026-12-08 18:12 · personal-mail`, and it gains `- reply to: m-0001` and `- sent: by the assistant, after your yes in the conversation`, or `- sent: by you`. A draft that is discarded is removed, with a log line.

Then:

1. **A line in the job's `log.md`**, written to the person. It starts with the new stage when the stage changed: `- 2026-12-08: interviewing. Dana Whitfield at Acme asked for a first call and offered Thursday 10:00 or Friday 14:00.` Otherwise: `- 2026-12-08: Acme confirmed they received your application.`
2. **The tracker row:** `last_event_on`, if the message is newer than the date already there; `stage`, `step`, `stage_since` and `reached` when the stage changed; `channel` and `contact` the first time a person writes; `round` and `interview_at` for interviews; `check_by` as `replies.md` describes.
3. **The inbox**, where the table above says so. A job has at most one open `reply` item: a newer message that needs an answer replaces the draft and raises the item's version. The old draft is removed and the new one is written after the newest message, with the next id.

## A new approach

A recruiter writes about a job the person never applied to. It is a lead, and what to do with it is theirs to say.

1. Add a tracker row at `lead · captured`: the company and title as the message gives them, or "not named"; `source` is the channel's name; `channel` and `contact` are filled; `match` is empty, because nothing has been scored.
2. Create the job folder with `messages.md` and `log.md`. Add a `seen.csv` row with result `tracked` and the message's key.
3. Add one `question` item: who wrote, about what, and the choices: have it scored, answer them, or leave it. Scoring is done by `../../job-discover/SKILL.md`, as for a posting the person brings, when they say so.

Do not answer an approach, and do not open a posting it links to, in a scheduled run. Mass mail from job sites ("12 new jobs for you") is not an approach; it is not job mail at all and is not recorded.
