# Counting, the review file and the run's entry

## Where each figure comes from

Every figure is for a period with a first and a last day, both included. "In total" is since the search began.

| Figure | Counted from |
|---|---|
| Postings read | Rows in `seen.csv` whose result is `tracked` or `no-match`, by `first_seen`. The dashboard's figure includes every such row; here rows whose `source` is `person` or a channel's name are jobs the person or a recruiter brought; count them apart, as "brought to you" |
| Shortlisted, Confirmed, Applied, Interviewing, Offer | Jobs that entered the stage in the period: lines in each job's `log.md` that start with that stage's name, by the line's date. A line dated before the period, or one that says the event happened earlier than it was recorded, belongs to the day it happened. "Confirmed" is the `preparing` line. In total: the tracker's `reached` column, whatever the job's level or stage is now, as the dashboard's funnel does, except that a job added when it was already applied to, whose log has no `shortlisted` line, counts from Applied onward only. Say how many such jobs there are |
| Answered by a person | Applied jobs where a person on the employer's side got in touch: an incoming message of kind `message`, `interview invitation`, `interview update`, `task` or `offer`, or a `told by you` entry about contact from them, by the date of the first one. A rejection counts only when a named person sent it, not a no-reply address. A message noted as possibly not from the employer does not count |
| Closed, by reason | Tracker rows at `closed`, by `step` and `stage_since`: `rejected`, `no-response`, `skipped`, `expired`, `no-match`, `withdrawn` |
| Per source | New: rows in `seen.csv` by `source` and `first_seen`; the file holds each posting once. Seen in lists: the sum of that source's "postings seen" over the lead runs' entries, which counts a posting again each time a run meets it, so it is not the "Postings read" of the numbers table and is larger; leave the column out where the entries do not give it per source. Shortlisted: tracker rows by `source` and `found_on`, with `match`. What the person did: those rows' `reached` and `step` now: `preparing` or further is "prepared", `closed · skipped` is "skipped", `shortlisted · to-confirm` is "undecided" |
| Per search | Rows in `seen.csv` by `source`, `search` and `first_seen`: new is every `tracked` or `no-match` row, shortlisted the `tracked` ones, no match the rest. What the person did with the shortlisted ones comes from the tracker, as for a source. Rows with no `search` value were written before it was recorded: count them on one line, "search not recorded" |
| Runs | Entries in `routine-log.md` by routine and status, by the date in the heading. A late run, whose notes begin with `late run`, is a run like any other, and the days it stood in for are listed as caught up late, not as missing: a day is missing only when no run, on time or late, covers it. An entry written during a conversation is counted apart from the scheduled ones. Missing runs are counted from a routine's first entry in the log, or from the date on step 7's line if that is later. The sums of a routine's own lines, such as postings seen or messages read, come from those entries |
| Scheduled | Step 7's line in `setup.md` |
| Skip reasons | The `notes` of rows at `closed · skipped`, and the log line that closed them |
| Waiting for you | Open items in `inbox.md` by kind and `raised` date |

If two sources disagree, such as the tracker and a job's log, give the tracker's figure and say under "Notes" which job it was and what each file says. For a match level, the job's `evaluation.md` is where it was decided, so use that and note the tracker's. Do not repair it here; say that it can be put right if they ask.

## What counts as stalled

Name each job or item. Days are calendar days up to today.

| Where it is | Stalled when | What would move it |
|---|---|---|
| A `reply` item | Open 2 days or more: the employer is waiting | Their approval, in a conversation |
| A `reply` item that is a follow-up | Open 2 days or more. Nobody is waiting but them | Their approval, or a discard |
| A `question` item | Open 5 days or more, or sooner if the message it is about asked for an answer by a day that is within three days or has passed | Their answer |
| `interviewing · scheduled` | The round's time has passed | The next reply check marks it held; say so, and do not mark it here |
| An `offer` item | Always named, with the deadline | Their decision |
| A job with a `submit tried` line | Always named | Their word on whether it arrived |
| An `application` item | Open 5 days or more, or its job closes within 7 days | Their check and approval |
| An `input` item | Open 5 days or more | Their answer |
| A `match` item | Open 7 days or more; give the count and the oldest, and name any that close within 7 days. A match that was set aside and has come back is counted from the day it came back, and is said to have been set aside | Their choice |
| `preparing · drafting` | In that step 3 days or more | A drafting run; say whether `prepare-drafts` is scheduled |
| `interviewing · to-schedule` | 2 days or more | The reply that agrees a time |
| `applied · waiting` or `interviewing · awaiting-result` | `check_by` has passed | The next reply check acts on it. If the date itself looks wrong against the waiting times in `../../job-track/references/replies.md`, say so under "Notes" and leave it |
| `lead · captured` | 7 days or more | Their word on a recruiter's approach, or a tip with no posting |
| A `problem` item | Open 3 days or more | A fix, with the skill that owns the source or channel |
| A job set aside | Its posting closes before its `check_by` | Their choice, sooner than planned |

## Patterns worth a suggestion

Look for these, and suggest only where the counts are large enough to mean something. As a rule of thumb, fewer than three cases is an anecdote and gets no suggestion; with three to nine, put it as a question and say the number is small.

| The numbers show | Suggest | Owned by |
|---|---|---|
| A source or a search has read postings over three or more runs and shortlisted none, or everything it shortlisted was skipped | Pause it, or change its terms | `job-sources` |
| Five or more lead runs in a row found no new posting, while jobs are still live | Add a search term, widen a place, or add a source | `job-sources` |
| A source could not be read in several runs | Fix or remove it | `job-sources` |
| Three or more skips share a reason, such as pay or place, and no rule under "Learned from skips" covers it | Put that into the goal or the search, so those are not shortlisted | `job-profile`, `job-sources` |
| A rule under "Learned from skips" has stayed `unconfirmed` for a week | Ask whether to keep it | `job-profile` |
| Two lines of the goal say the same thing, cover the same subject, or pull against each other | Combine them into one, or ask which is meant | `job-profile` |
| Most `possible` matches are skipped | Tighten the `still possible if` line | `job-profile` |
| Matches wait longer each week, or ten or more are open | Go through them together, or shortlist fewer | `job-inbox`, `job-profile` |
| Ten or more applications are older than two weeks with no answer from a person | Look at one sent application against its posting together; consider where the strong matches are | The person, then `job-profile` or `job-sources` |
| Applications are out and no channel is set up | Set up reading replies | `job-channels` |
| A routine does not run at its own time on most days, meaning more than half of the days it was due in the period. A late run was not at its own time | Move it to a time the computer is on | `job-search-guide` |
| Interviews were held and none went further, three or more times | Write down what was asked after each round; practise | `job-interview-prep` |
| Nothing new has been read for two weeks and no job is live | Widen the search, or pause it | `job-sources`, `job-search-guide` |

## The review file

`reviews/2026-12-11.md` in the workspace. Written to the person.

```markdown
# Review · 2026-12-11
- period: 2026-12-05 to 2026-12-11
- written: 2026-12-11 16:00, by the weekly-review routine
- previous: reviews/2026-12-04.md

## In short
Four applications went out this week and Litware asked for a first call, which is on Thursday. Two matches have
waited more than a week, and the Trey Research follow-up is still waiting for your approval. Brightboard's second
search has found nothing you wanted in three weeks.

## The numbers
| | This period | The one before | In total |
|---|---|---|---|
| Postings read | 96 | 142 | 412 |
| Shortlisted | 12 | 19 | 58 |
| Confirmed by you | 5 | 6 | 21 |
| Applied | 4 | 3 | 14 |
| Answered by a person | 2 | 1 | 5 |
| Interviewing | 1 | 0 | 2 |
| Offers | 0 | 0 | 0 |
| Closed | 1 rejected, 1 no response, 6 skipped | 2 skipped | 2 rejected, 1 no response, 30 skipped, 3 expired |

## Waiting for you
- 1 reply to approve: Trey Research, since 9 December. Marco Ruiz has not been answered.
- 7 matches to confirm, 2 strong. The oldest is from 2 December.

## Stalled
- **Trey Research, follow-up draft:** waiting for your approval for 2 days.
- **Alpine Ski House, match:** open since 2 December; the posting closes on 15 December.

## Where the matches come from
| Source | Seen in lists | New | Shortlisted | You prepared | You skipped | Undecided |
|---|---|---|---|---|---|---|
| brightboard | 84 | 20 | 9 (2 strong) | 4 | 3 | 2 |
| litware-careers | 12 | 2 | 2 (1 strong) | 1 | 0 | 1 |

| Search | New | Shortlisted | No match | You prepared | You skipped |
|---|---|---|---|---|---|
| brightboard · "senior product manager" | 14 | 9 (2 strong) | 5 | 4 | 3 |
| brightboard · "head of product" | 6 | 0 | 6 | 0 | 0 |
| litware-careers · look for | 2 | 2 (1 strong) | 0 | 1 | 0 |

## Why you skipped
- Pay too low: 4 of 6.

## Replies
Of 14 applications: 5 were answered by a person, 2 were rejected, 1 closed with no response, 2 led to interviews.
Replies are read from personal-mail, hourly.

## Routines
| Routine | Scheduled | Runs in the log | Missing or cut short |
|---|---|---|---|
| find-leads | weekdays 08:00 | 5 | none |
| check-replies | hourly 08:00 to 19:00 on weekdays | 52 | Friday 5 December: none after 13:02 |

## Since the last review
- Applied rose from 3 to 4. Postings read fell from 142 to 96.
- Last week's suggestion to pause the alumni board: you said no on 5 December.

## Suggestions
1. **Pause or reword "head of product" on brightboard.** It has read 61 postings in three weeks and shortlisted none.
   - owned by: job-sources
2. **Put a pay floor into the search.** 4 of the 6 matches you skipped this week were skipped for pay.
   - owned by: job-profile

## Notes
- Tailspin Analytics: the tracker says `strong`, its evaluation says `possible`. The figures above use the evaluation's.
```

- The header's `period` is what the next review starts from.
- "The one before" is copied from the previous review's first column. The first review has no such column, and its period and its total are the same, so it shows one column of figures and says why.
- A suggestion gains `- you said:` with their answer and the date when they give one. If the answer names a time to ask again, add `- ask again: 2026-12-21`; the next review after that day raises it once more.
- A part with nothing in it is left out, except "Suggestions", which then reads "None this time", with a line saying whether the search is running well or is too young to read.

## The inbox item

One item, only when something is stalled or suggested:

```markdown
## i-0044 · question · review
- version: 1
- raised: 2026-12-11
- summary: Review of 5 to 11 December: 2 things have stalled and there are 2 suggestions. Ask me to go through it, or open the review.
- link: reviews/2026-12-11.md
```

On the dashboard it is a `question`: `company` is "Weekly review", `title` the period, `details` the stalled things and the suggestions, one pair each, and `links` points to the review file. With something stalled and nothing suggested, the summary ends "and there are no suggestions". It is removed when they have gone through the review, or when the next review replaces it.

## The run's entry

```markdown
## 2026-12-11 16:00 · weekly-review · complete
- period: 2026-12-05 to 2026-12-11
- runs read: 5 find-leads, 5 prepare-drafts, 52 check-replies
- postings read: 96
- shortlisted: 12
- confirmed: 5
- applied: 4
- answered by a person: 2
- interviewing: 1
- offers: 0
- waiting for you: 8 (oldest: 9 days)
- stalled: 2
- suggestions: 2
- inbox items added: 1
- notes: saved as reviews/2026-12-11.md.
```

- `waiting for you` counts the open items before this review's own. `stalled` counts the lines under "Stalled": matches that have waited too long are one line, however many there are.
- **Status** is `complete`; `nothing to do` when the period holds no run and no change to any job, in which case no file and no item are written; or `stopped` with the reason, such as setup unfinished or the search finished.
- A review the person asked for in a conversation is logged the same way, with `· weekly-review ·` in the heading, so the next one starts from the right day.
- If choices from the dashboard were carried out at the start of the run, the entry also carries the `decisions:` line, as the other routines' entries do.
- The dashboard's `runs` line reads `Reviewed 2026-12-11 16:00 · 2 stalled, 2 suggestions`.

## The closing message

Two or three sentences: the one thing most worth their attention, what is stalled, and that the review is saved, with its file name. When there was nothing to review, one sentence.
