# The run's entry

Every run of this skill that reads a channel or checks the dates adds one entry to `routine-log.md`, newest last. The numbers are counted, never estimated.

## When something came

```markdown
## 2026-12-08 13:02 · check-replies · complete
- channels checked: 2 of 2
- messages read: 7
- about tracked jobs: 5
- recorded: 1 interview invitation, 1 rejection, 1 receipt, 2 other
- new recruiter approaches: 1
- not job-related: 1
- replies drafted: 1
- follow-ups drafted: 0
- closed as no response: 1
- inbox items added: 3
- notes: Acme asked for a first call (Thursday 10:00 or Friday 14:00). Litware said no. Proseware closed after 30 days without a reply.
```

- **messages read** counts the new messages read in this run. An earlier message in the same conversation that is already recorded is not counted. It is the sum of "about tracked jobs", "new recruiter approaches" and "not job-related".
- **recorded** breaks down "about tracked jobs" by kind, and its parts add up to it. With none, write `recorded: none`.
- **not job-related** is a count and nothing else. No sender, no subject.
- **channels checked: 1 of 2** names the one that was not read and why: `(linkedin: not due until 14:00)` or `(linkedin: sign-in needed)`.
- **notes** names every job whose stage changed, so that a misread message can be corrected from the log.
- If choices from the dashboard were carried out at the start of the run, the entry also carries a `decisions:` line, as in `- decisions: 2 carried out (1 edit, 1 interview brief), 1 approved and waiting, 1 came back (a brief for a round already held), 1 left undecided`. Leave out the parts that are zero.

## When nothing came

A run that found no new message, no date to act on and no choice from the dashboard to carry out writes a short entry, and adds nothing to the inbox:

```markdown
## 2026-12-08 14:02 · check-replies · nothing new
- channels checked: 1 of 2 (linkedin: not due until 18:00)
```

Hourly runs make many of these. That is intended: the entry is what tells a quiet hour from a run that did not happen. A `- notes:` line is added only for something worth knowing, such as a first read of a channel and how far back it went, or a late run, whose notes begin with `late run: due <when>`, as `WORKSPACE.md` describes under "Every run".

A run with no new mail that did act on a date or carry out a choice is `complete`, with the full block and zeros where nothing was read.

## Status

`complete`; `nothing new`; `partial` when a channel that was due could not be read, with its name and the reason; or `stopped` with the reason, such as setup unfinished.

## The closing message

One to three sentences. Lead with an interview invitation or an offer if there is one, with the job, the time or deadline, and what is waiting for them. Then what else changed, and how many replies are waiting for their approval. When more than three jobs changed, name the invitation or the offer and count the rest; the entry's notes name each one, and the briefing reads them. Two things are always named, however many there are: an application whose late confirmation arrived, and a message that looks like a scam, with a plain "do not answer it". When nothing came, one sentence.

## In a conversation

A check the person asked for is logged in the same way, with `· check-replies ·` in the heading, so the next run starts from the right place. What you tell them is the same content in plain sentences, job by job.
