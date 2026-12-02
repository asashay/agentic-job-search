# The interview brief

One file per job, `jobs/<id>/interview-prep.md`, holding the brief for one round. About sixty lines. Written to the person, as "you".

## Layout

```markdown
# Interview brief · litware-senior-pm-billing
- for: v-0002 · round 2
- round version: 2
- written: 2026-12-08
- built from: interviews.md, posting.md, evaluation.md, submitted.md, messages.md, profile.md
- company background: from the posting only

## The practical details
- When: Thursday 10 December, 10:00 to 10:45, Berlin time
- Format: video call, 45 minutes
- With: Priya Raman, Head of Product; Tom Becker, Engineering Manager
- Where: https://meet.example/litware-pm-2
- They asked you to prepare: a ten-minute walk through a product you launched
- Taken from: Dana Whitfield's email of 7 December; the time was moved on 8 December

## Who you are meeting
- Priya Raman, Head of Product. The posting says the role reports to her.
- Tom Becker, Engineering Manager. Nothing more was given.
- Litware, from the posting: billing software for mid-sized companies, about 300 people, the product team is 12.

## What this round is likely to cover
A head of product and an engineering manager together, with a prepared walk-through, is likely a round about how
you work: how you decide what to build, and how you work with engineers. Pay and timing were covered in round 1.

## Likely questions, and your stories
1. **"Walk us through a product you launched."** Your invoice-matching launch at Fabrikam Pay: the problem, the
   three options you weighed, the result (matching time down from two days to four hours). Profile: Fabrikam Pay, 2021 to 2024.
2. **"How do you prioritise when engineering disagrees?"** The pricing-page rebuild you postponed after the
   payments team's estimate. Profile: Fabrikam Pay, 2021 to 2024.
3. **"What do you know about billing for subscriptions?"** No story in your profile for this. Worth thinking of
   one before the call, or of how your payments work carries over.

## Gaps they may ask about
- **No direct billing experience.** True. The closest is three years in payments, which shares the reconciliation
  and compliance side. You could say what you would need to learn first.
- **You have not managed managers.** True: your largest team was six. The posting asks for it as "a plus".

## What you have already told them
- Pay expectation: "€100,000 a year" (application form, 5 December)
- Notice period: "three months" (application form)
- Earliest start: "February 2027" (your reply to Dana, 9 December)
- In round 1 you said you prefer hybrid, two days in the office (your notes after round 1)

## Questions you could ask
- How is the product team split between billing and payments?
- What would the first three months look like?
- Dana mentioned a reorganisation in round 1. What changed?

## Not known yet
- Whether the walk-through should use slides. Dana's email does not say; she is the one to ask.

## After round 1
- Asked: why leave Fabrikam Pay; pay expectation; when you could start.
- Went well: the invoice-matching story.
- Next time: shorter answer on why you are leaving.
- You told them: hybrid, two days in the office.
```

## The header

| Line | What it holds |
|---|---|
| `for` | The round's id and number, from `interviews.md` |
| `round version` | The round's version when the brief was written. If the round's version is now higher, the brief is out of date |
| `written` | The date |
| `built from` | The files that were read |
| `company background` | `from the posting only`, or the pages read and when, such as `litware.example/about, read 2026-12-08` |

## Rules for each part

- **The practical details** are copied from the round's block, with the time written out in full and the `as written` text kept where the block has one. End with which message they came from, so the person can check.
- **Stories** are pointers, not scripts: which piece of work, what the point of it is, the result as the profile gives it, and where in the profile it is. One or two lines each. The same story may answer two questions; say so instead of repeating it.
- **A question with no story** keeps its place in the list. It is not moved to the end or dropped.
- **Gaps** start with what is true. Then the nearest thing the profile does hold, and what they could say about closing it. A gap the posting calls "a plus" or "nice to have" is said to be that.
- **What you have already told them** quotes the answer and says where it was given. Only what this employer was told belongs here; an answer given to another employer is not theirs to know. If something told to this employer disagrees with the profile as it stands, such as a count of years, say so. If two answers disagree, such as two different start dates, or do not add up, such as a three-month notice period and a start date two months away, say so plainly at the top of this part, without saying which is wrong: it is the first thing to settle before the call. A long free-text answer is quoted in its first sentence, with where the rest can be read.
- **Questions you could ask** come from this job's own material. Leave out anything the posting or an earlier round already answered.
- **Not known yet** names who can answer each point. If the answer needs a message to the employer, say that a reply can be drafted for them to approve; do not draft it here.

## When the round changes

`job-track` raises the round's version when a time, a link or an interviewer changes. From then on the brief's `round version` is lower than the round's, and:

- the dashboard shows the round without "Brief ready", says the brief was written before the change, and offers the button again;
- the brief file is left as it is until the person asks again. Then the practical details and the header are rewritten; the other parts are rewritten only if who they are meeting or what they were asked to prepare has changed.

## A proposed round

If no time is agreed yet, "When" reads "Not fixed. They offered Thursday 10 December 11:30 or Friday 11 December 14:00", and the rest is written as usual.
