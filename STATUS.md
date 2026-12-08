# Status

Built, and tested against made-up data only. Done: the workspace template, the dashboard page, eleven skills and four scheduled routines.

## What has been tested

- **Setup, profile and goal** (`job-search-guide`, `job-profile`): tested once.
- **Search plan, finding and shortlisting, answering what is waiting** (`job-sources`, `job-discover`, `job-inbox`): tested twice, against a made-up job site kept in local files. Both rounds behaved as intended; the smaller fixes from the second round have not been re-run.
- **Drafting and submitting an application** (`job-prepare-application`, `job-apply`): tested twice, against made-up application forms kept in local files, and behaved as intended both times; the smaller fixes from the second round have not been re-run.
- **Connecting mail, reading replies, recording interviews, drafting and sending answers** (`job-channels`, `job-track`): tested twice, against a made-up mailbox kept in local files, and behaved as intended both times; the smaller fixes from the second round have not been re-run.
- **Weekly review and interview brief** (`job-review`, `job-interview-prep`): all four of their test cases ran, against made-up data in local files, and behaved as intended: a brief asked for on the dashboard, getting ready in a conversation, a review in a conversation, and the unattended weekly review. The fixes from that round have not been re-run.
- **A whole search, end to end:** one made-up search was run from the first hello to an accepted offer, in ten stages with a fresh session for each, on two Claude models (Opus 5.5 and Sonnet 5.5); every stage behaved as intended on both. What it exposed, above all that finishing a search was not described, was fixed, and the whole search was then run a second time on both models: all twenty stages passed again and the fixes were seen working. That second run led only to wording changes, which have not been run.

## What has not been tested

- The LinkedIn and Indeed recipes have not been checked against the live sites.
- No form has been filled in or submitted on a real site.
- The recipes for Gmail and LinkedIn messages have not been checked against the live services. No real mailbox has been read and no real message sent.
- It has not been run on another vendor's assistant.
- The match levels were cut to strong and possible after the test runs. That change has not been run, and the test cases still expect the earlier sorting in places.
- Setup now offers options to pick from for each goal question, and suggests sources by country and remote work as a list to pick from. Neither has been run.
- Each posting now records the search that found it, and runs log their counts per search. The dashboard shows these figures; the page was checked with sample data only.
- The check of a site's automated-use policy when it is added, and the warning the person acknowledges, have not been run.
- Send on the dashboard now opens the assistant's app on a new session. The Claude and ChatGPT link forms were read from the apps' own code and opened once by hand; the ChatGPT one was seen to open a new thread with the request filled in. Discuss in chat was seen to open a session from the page; Send's link from the page has not been run. No Kimi link that carries a request was found; its home link was seen to open the app.
- The optional daily check for updates to the skills, for a cloned folder and for a ZIP download, has not been run.
- Channel checks now read only since the last check, and the first read defaults to the last 24 hours, chosen in setup. Earlier tests used a fixed 14 days; this has not been run.
- Closing the run's own browser tabs and tab group at the end of every run has not been run.
- Learning a sorting rule from the reason given with a skip has not been run.
- Send now passes the choices in the link and writes no file when the assistant has a link. Not run from the page yet.
- The dashboard's five-column layout, with the clicked column widening, and its "Submit approved now" button were checked in a browser with sample data only.
- One-click options on questions were checked on the page with sample data; writing and carrying them out has not been run.
- The model plan in `MODELS.md` has not been tested. Nothing has been run on a fast-tier model such as Claude Haiku.
