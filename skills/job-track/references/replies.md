# Replies, follow-ups and waiting times

## When a reply is drafted

| The message | Draft? |
|---|---|
| Asks a question the profile can answer | Yes |
| Offers interview times, or asks when they are free | Yes. See "Agreeing a time" |
| Asks for a document that already exists, such as the resume that was sent | Yes, naming the file to attach |
| Asks for a pay expectation | Yes if `pay expectation` is in the standing answers. Otherwise a `question` item |
| Asks something only they know: availability beyond what the goal says, references, why they left a job | No. A `question` item with the message; the reply is drafted from their answer |
| Makes an offer, or asks them to accept or decline anything | No. An `offer` item, or a `question` item |
| Sets a task, or points to a booking page or a form | No. A `question` item saying what is asked and by when |
| A rejection | No, unless they ask for a thank-you or a request for feedback |
| A receipt, or "we will be in touch" | No |

A job has one open `reply` item at a time. If a second message arrives before the first is answered, the draft is rewritten to answer both, and the item's version goes up.

## Writing it

- **Short.** Most replies are two to four sentences. Answer what was asked, in the order it was asked.
- **Their voice.** Plain, first person, the way they write. Read "In my words" in `goal.md` and any earlier message of theirs in this conversation. Match how the employer addressed them: first names if they used first names.
- **Their language.** Reply in the language of the message, if the profile says they have it. If it does not, draft in their own language and say so on the item.
- **Only facts from the profile.** Nothing about their experience, pay or availability that the profile, the goal or the standing answers do not hold.
- **Promise nothing new.** Do not agree to a start date, a pay figure, a location, a test or a deadline unless the person has said so.
- **No signature block.** A first name is enough; their mail adds the rest if they have set one.
- **Nothing the employer did not ask for**, and no chasing inside an answer.

### Agreeing a time

You do not know their calendar. So:

- If times are offered, draft a reply taking the first one, and put on the item: "They offered Thursday 10:00 or Friday 14:00. I drafted Thursday; change it if that does not suit you."
- If they ask when the person is free, do not invent times. Add a `question` item asking for two or three slots, and draft from the answer.
- If there is a booking link, it is theirs to use. The item gives the link and says no reply is needed once they have booked.
- Write times as the employer wrote them, with the time zone if they gave one.

## The reply item

One item in `inbox.md` for the job, of kind `reply`:

```markdown
## i-0420 · reply · wingtip-group-pm
- version: 2
- raised: 2026-12-08
- summary: Draft: "Thursday at 10:00 works for me…" · version 2
- answers: m-0004, Dana Whitfield, 2026-12-08 14:10
- note: They offered Thursday 10:00 or Friday 14:00. I drafted Thursday; change it if that does not suit you.
- suggested: approve
```

`suggested: approve` is set only when the draft needed no choice of yours on their behalf: no time picked, nothing left for them to check. The dashboard shows their message, the draft in full, who it goes to and on which channel, and the note.

What they can do with it:

| Their answer | What happens |
|---|---|
| Approve | Confirmation C3 for that version. In a conversation it is sent now, and no `- approved:` line is needed for an item that goes out at once. From the dashboard it waits for the next conversation, as `../../job-inbox/SKILL.md` describes |
| Edit, with their wording or a note | The draft is rewritten: their own wording is used as given; a note is carried out. The version goes up and it is shown again. An edit is not an approval of the result unless they gave the full wording themselves and said to send it |
| Discard | The draft is removed and the item with it; a log line says so. The job stays where it is, and nothing more is drafted for that message. `check_by` is set again, as the table at the end says, so that the next run does not draft the same thing afresh |

## Follow-ups

A follow-up is a drafted reply like any other: it is suggested, approved by the person (C3), and sent in a conversation.

- **Only where there is someone to write to.** By default, only when a person on the employer's side has written about this job, or an interview has been held. An automated receipt, a name on the posting, or a no-reply address does not count.
- **One per stage.** One while `applied`, one after interviews. To tell whether one has gone out, look in `messages.md` for a sent message marked `- follow-up: yes` since the job entered its stage.
- **In the same conversation**, to the same person, three sentences at most: what it is about, that they remain interested, and one question about timing. No pressure, no new claims, no apology.
- **Never** when the posting has closed, when the job is closed, or when their last message said when to expect an answer and that date has not passed.
- The `follow-ups` line in `goal.md` changes the default: `never`, or `always once`, which allows one follow-up with no conversation if the posting or the confirmation gives an address a person reads.
- **Its item** says it is a follow-up in the `note` line, and carries `suggested: approve`, since the text makes no choice on their behalf. Whether to chase at all is still theirs: discarding it is as good an answer as approving it.

## Waiting times and `check_by`

`check_by` is the date on which silence means something. Set it each time something happens:

| What happened | `check_by` |
|---|---|
| The application was submitted | 30 days later. Set by `job-apply`. An automated receipt that names a time, such as "within two weeks", does not change it |
| A person wrote, and no reply is needed | 7 working days after their message, or 2 working days after the date they said they would answer by |
| A reply of theirs went out | 7 working days after it was sent. A reply that fixes an interview time follows the next row instead |
| An interview was scheduled | The day after the interview, so the round is marked held. The same when the time is one they accepted and the employer has not confirmed yet |
| The job was closed, for any reason | Empty |
| An interview was held | 2 working days after the date they gave for an answer, or 5 working days after the interview if they gave none |
| A follow-up went out | 7 working days after it was sent. When that passes, the job closes as no response |
| A message of theirs is waiting for the person's reply, or a follow-up is drafted and waiting for their approval | Empty. The inbox item is what waits; the employer is not the one who is late |
| They discarded a follow-up | 7 working days after the discard, or the wait their note names, counted in calendar days ("another week" is seven days on), or the date it gives. When it passes, a follow-up is suggested once more |
| An offer is waiting for their decision | The employer's deadline, if they gave one. Nothing happens by itself when it passes; it is there so the briefing can say the date is near |
| They discarded a reply to a message | As for "A person wrote, and no reply is needed", counted from the day of the discard |

Working days are Monday to Friday. "Next week" in a message means by that week's Friday. When several rows fit, the newest thing that happened decides. The person can change any of these by saying so. A wait named in the note of a discard belongs to that decision and is carried out with it, in a scheduled run too; it is not a wider instruction. A changed wait is noted after the `follow-ups` setting in `goal.md`, as in `only in a conversation; wait 14 days after applying`, through `../../job-profile/SKILL.md`.

When `check_by` passes, the main skill's table under "When nothing comes" says what happens. Closing a job as no response adds a log line, `- 2027-01-04: closed · no-response. No reply in 30 days, and nobody there had written.`, and removes any open item for it.
