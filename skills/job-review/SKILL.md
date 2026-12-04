---
name: job-review
description: The regular check-in on a job search, built only from the workspace's own files - what has stalled, what is waiting on the person, where the matches come from and what they did with them, how many applications got an answer, whether the scheduled runs are actually running, and at most three suggestions for what to change. Use this whenever they ask "how is my search going?", "weekly review", "what's working?", "which sources are worth it?", "why am I not getting interviews?", "what's stuck?", "am I wasting my time on LinkedIn?", "give me the numbers", or "what should I change?"; and for the scheduled weekly-review routine. It reads no mail and opens no website, changes nothing in the search plan, the goal or the tracker, and never quotes a statistic it did not count.
---

# Job review

A job search produces a lot of small events and very little feedback. This skill steps back once a week and says, from the files alone, what happened, what is stuck, and what might be worth changing. It reports and suggests. It decides nothing:

**Every number is counted from the workspace, and every change is the person's to make.**

Read the workspace's `WORKSPACE.md` first. How each figure is counted, the review file's layout and the run's entry are in [references/review.md](references/review.md).

## How this starts

| What starts it | What you do |
|---|---|
| The `weekly-review` routine, with nobody there | [Write the review](#writing-the-review), save it, leave one item if there is something to decide, write the run's entry |
| "How is my search going?", "weekly review" | The same, then [go through it with them](#going-through-it) |
| A narrower question: "which sources are worth it?", "what's stuck?" | Answer that question from the same counts, in a few lines. No review file is written for a question answered in passing |
| "Why am I not getting interviews?" | Give the numbers that bear on it, say plainly what they can and cannot show, and offer the full review |
| They answer a suggestion from an earlier review | [Going through it](#going-through-it), from that review's file |

**The period** is from the day after the last review's period ended until today. The first review covers everything since the search began, and says so: from the day the workspace was set up, which is the earliest date in `setup.md`. Something that happened before that day and was recorded later, such as an application made before setup, is counted in the totals and not in the period. In a conversation, a period they name is used instead.

## Writing the review

Read `tracker.csv`, `routine-log.md`, `seen.csv`, `inbox.md`, `search-plan.md`, `channels.md`, `setup.md`, `goal.md`, the `log.md` of each job that changed in the period, and the newest file in `reviews/` if there is one.

Then work out these parts. Leave a part out when it has nothing in it.

| Part | What it says |
|---|---|
| **In short** | Three or four sentences: what moved, what is stuck, and the one thing most worth their attention |
| **The numbers** | Postings read, shortlisted, confirmed, applied, answered by a person, interviewing, offers, and how jobs closed: for this period, for the one before, and in total |
| **Waiting for you** | Open inbox items by kind, with the oldest of each. A reply an employer is waiting for comes first |
| **Stalled** | Jobs that have sat too long at a step, each named, with since when and what would move it. The limits are in the reference |
| **Where the matches come from** | Per source: postings read, new, shortlisted, and what the person did with those: prepared, skipped, still undecided. The same per search, so a search that finds nothing useful can be reworded or dropped |
| **Why you skipped** | The reasons given for skipped matches, grouped, when three or more share one |
| **Replies** | Of the applications sent, how many got a person's answer, a rejection, an interview, or silence; and whether a channel is reading replies at all |
| **Routines** | For each scheduled routine: what was scheduled, how many runs are in the log, and which days are missing or were cut short |
| **Since the last review** | What changed against the previous review's numbers, and what became of its suggestions |
| **Notes** | What could not be counted, and where two files disagree, such as a match level in the tracker and in the job's evaluation. Named, not repaired |
| **Suggestions** | At most three. See below |

Four rules for the whole review:

- **Counted, never estimated.** A figure that cannot be counted from the files is left out, and the review says it could not be counted.
- **Small numbers are said to be small.** With fewer than about ten of something, give the counts and do not call it a trend or a rate. "2 of 4 applications got an answer" is a fact; "a 50% response rate" is not a finding.
- **No outside yardsticks.** Do not compare with "typical" response rates or market averages. You have not counted those.
- **Nothing about the person.** The review describes the search, not their effort or their worth. "Seven matches have waited more than a week" is enough.

### Suggestions

A suggestion is a pattern in the numbers, what could be changed, and which skill would change it. The reference lists the patterns to look for. For each one:

- **Say what the numbers show first**, then the suggestion: "Brightboard's search for 'head of product' has read 61 postings in three weeks and shortlisted none. It could be paused or reworded."
- **Offer, never do.** Pausing a source, changing the goal, raising the bar for a match, moving a routine's time: each is done by the skill that owns it, after the person's yes.
- **At most three**, the most consequential first. More than that is a list nobody acts on.
- **Do not repeat what they declined.** A suggestion they said no to is not made again for four weeks, unless its numbers have changed a lot or they ask. "Not now" with a time, such as "ask me again next week", is different: it is raised again at the first review after that time, if the numbers still show it.
- **None is a fine result.** A search that is running well, or one too young to read, gets no suggestions. Say which it is.

### Saving it

1. **Write `reviews/<date>.md`** in the workspace, as the reference lays out. A second review on the same day replaces the first.
2. **Leave one inbox item, if there is something to decide:** a `question` item headed `review`, with the period, how many things are stalled and how many suggestions there are, as in `## i-0044 · question · review`. An earlier review's item still open is replaced by it. With nothing stalled and no suggestion, no item is added. In a conversation where they go through the review there and then, add the item only if they stop with a suggestion still unanswered.
3. **Write the run's entry** in `routine-log.md`, and rewrite `dashboard-data.js`.
4. **End with two or three sentences:** the one thing most worth their attention, what is stalled, and where the review is.

The review changes nothing else. In particular it does not close a job whose date has passed, draft a follow-up, or bring back a job that was set aside: `../job-track/SKILL.md` and `../job-inbox/SKILL.md` do those, and the review only says they are due.

## Going through it

In a conversation, do not read the file out.

1. **Give "In short"**, and the two or three numbers that carry it. Ask what they would like to look at: what is stalled, where the matches come from, or the suggestions.
2. **Stalled things first, if they want them:** each one in a line, with what would move it. Most are answered by another skill: a waiting match by `job-inbox`, an unanswered question by `../job-prepare-application/SKILL.md`, a passed date by `job-track`. Hand over when they say go.
3. **Suggestions one at a time.** Say what the numbers show and what could change, and wait for an answer:
   - **Yes:** hand over to the skill that owns the change: `../job-sources/SKILL.md` for a source or a search, `../job-profile/SKILL.md` for the goal or what counts as a match, `../job-channels/SKILL.md` for a channel, `../job-search-guide/SKILL.md` for a routine's schedule or for pausing the search.
   - **No**, or **not now:** leave it. Do not argue the case twice.
   - Either way, write their answer under that suggestion in the review file, as in `- you said: no, keep it (2026-12-12)`, so the next review knows.
4. **When every suggestion has an answer**, or they have had enough, remove the review's inbox item and rewrite `dashboard-data.js`.

If they ask why something is so, such as why no interviews have come, say what the files can show: how many applications are out and for how long, at which match level, whether a person ever answered. Then say what they cannot show: why an employer chose someone else. Offer what can be looked at together, such as one sent application against its posting.

## What you never do here

- State a number that was not counted from the files, or fill a gap with an estimate.
- Quote a market average, a "typical" rate, or any figure from outside the workspace.
- Change the search plan, the profile, the goal, a channel, a routine or a tracker row. Suggestions are carried out by the owning skill, on the person's yes.
- Close a job, draft a message, or act on a date. Say that it is due.
- Read the person's mail or open a website. The review needs neither.
- Make more than three suggestions, repeat one they declined, or keep two review items open.
- Judge the person, or guess at reasons an employer never gave.
