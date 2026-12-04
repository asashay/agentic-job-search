# Run stats

Every discovery pass, scheduled or asked for, ends by saying in numbers what it did. The person uses them to see that the search is alive and where it is producing; the guide uses them to notice a routine that has gone quiet or a source that has broken.

The numbers are **counted, never estimated**. Keep a running tally from the first result you look at. If something could not be counted, write that on its line instead of a guess.

## What to count

Keep each of these per search, add the searches up for each source, and add the sources up at the end. A posting belongs to the search whose list it was first met in.

| Count | Add one when |
|---|---|
| **searches run** | a search, or a `look for:` list, has been read |
| **postings seen** | a result in a list has been looked at and its key worked out. A posting that appears in two searches is counted each time. Rows passed over because they do not fit a `look for:` line, and results older than the window a search covers, are not counted |
| **known, skipped from the list** | its key was already in `seen.csv`, so it was not opened |
| **opened** | a posting was opened to be read |
| **blocked** | an opened posting could not be read in full |
| **known, matched after opening** | an opened posting turned out to be a job already seen under another key (`same-job`) |
| **new** | an opened posting was read and scored for the first time |
| **shortlisted** | a new posting scored `strong` or `possible`. Keep the two apart |
| **no match** | a new posting scored `none` |
| **inbox items added** | an item was added to `inbox.md` during the run: matches, problems and questions together, including a set-aside job that came back. When this is not simply the number shortlisted, break it down in `notes` |
| **pages opened, protected sites** | a search results page or a posting was opened on a source marked `protected: yes`. Kept per site, to hold the daily limit |
| **closed as expired** | a waiting job's closing date had passed |

## Check that they add up

Before writing the entry, check all three. If one fails, find the miscount; do not adjust a number to make it fit.

- **postings seen** = known, skipped from the list + opened
- **opened** = new + known, matched after opening + blocked
- **new** = shortlisted + no match

"Already known" in the entry is the two known counts together.

## The entry

Add it to the end of `routine-log.md`:

```markdown
## 2026-12-01 08:04 · find-leads · partial
- sources checked: 4 of 5 (alumni-board: sign-in expired)
- searches run: 9
- postings seen: 142
- already known: 118 (115 skipped from the list, 3 matched after opening)
- opened: 27
- blocked: 0
- new: 24
- shortlisted: 7 (3 strong, 4 possible)
- no match: 17
- inbox items added: 8
- by source and search (seen / new / shortlisted):
  - linkedin-jobs: 61 / 9 / 4
    - "senior product manager": 40 / 6 / 4
    - "group product manager": 21 / 3 / 0
  - stepstone: 48 / 11 / 2
    - "senior product manager": 30 / 8 / 2
    - "group product manager": 18 / 3 / 0
  - web-search: 30 / 3 / 0
    - "senior product manager": 30 / 3 / 0
  - acme-careers: 3 / 1 / 1
- notes: first run of "group product manager" on linkedin-jobs, read two weeks back.
```

The heading is the date and time the run started, the routine's name, and its status. Every time written during a run, such as the `last run` marks, is that same start time. A pass the person asked for in a conversation is logged the same way, with the name `find-leads`.

"Sources checked" is counted out of the active sources. A paused source is not part of the total and gets no line under "by source and search".

Each search gets a line under its source, named as in the `search` column of `seen.csv`. A source read by a `look for:` line has no searches and gets its own line only. A source's searches add up to the source's line.

| Status | When |
|---|---|
| `complete` | every active source and every search's results list was read. Single postings that were blocked do not change this; they are counted under `blocked` |
| `partial` | a source, or a search's results list, could not be read. Name it in "sources checked" |
| `nothing to do` | there was nothing to run, for example every source is paused |
| `stopped` | the run could not start or had to end early. Give the reason as the only line: the search is paused, the plan is empty, the browser extension is not connected |

## Lines that are added only when they apply

- `closed as expired: 2`, when any waiting job's closing date had passed.
- `pages opened, protected sites: linkedin-jobs 62 (118 today)`, when a protected site was read. The figure in brackets is the day's total for that site over every run so far, which the next run adds to.
- `decisions: 4 carried out (2 prepare, 1 skip, 1 later), 1 approved and waiting, 1 came back, 1 not recognised, 2 left undecided`, when the run began by carrying out choices sent from the dashboard. Leave out the parts that are zero.
- `resolved: brightboard reads in full again`, when a source with an open `problem` item read cleanly and the item was removed.
- `notes:` for anything that explains the numbers:
  - **a first run** of a search, which read up to a fixed limit
  - **a limit reached**, such as "linkedin-jobs: 40 opened, about 15 more new ones left for the next run"
  - **a late run**, caught up after the app was closed or the computer asleep: the notes begin with `late run: due <when>`, as `WORKSPACE.md` describes under "Every run"
  - **a fallback**, such as a job board read from its visible page because its data list failed

## Rules

- **Zero is written as zero.** A source or a search that returned nothing still gets its line.
- **A sudden drop is a warning.** If a source that has been returning postings returns none, raise a `problem` item for it as well as recording the zero.
- **One entry per run**, even a stopped one. A missing entry is how a silent failure looks, and the guide relies on that.
- **"Waiting for the person"** in the closing message is the number of open items in `inbox.md`, of every kind.

## The closing message

The run ends by saying the same thing in up to four plain sentences. In a scheduled run this is what shows in the app's run history. If the run began by carrying out dashboard choices, say what was done with them first, in one or two sentences more; if there were none, do not mention them.

> Read 4 of 5 sources: 142 postings seen, 24 new, 7 shortlisted (3 strong, 4 possible). The alumni board needs you to sign in again. 8 items are waiting for you.

Lead with what was found and what needs the person. Leave the full breakdown to the log.
