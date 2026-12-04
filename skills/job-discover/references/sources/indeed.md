# Indeed job search
- reads: the job search on Indeed, in any country
- access: public, read in the person's own browser
- checked against the live site: not yet. Written from general knowledge of the site; the first test read is the real check

Indeed's terms restrict automated reading. The person was warned and said yes when the source was added. This is a protected site: keep to the daily limit and the pauses under "Protected sites" in the recipes README.

## Getting there

Use the address on the source's `where:` line. Indeed has one site per country, such as `www.indeed.com` for the United States, `uk.indeed.com` and `de.indeed.com`. Searching the wrong country's site returns the wrong jobs, so do not swap it.

- Searching and reading postings needs no sign-in.
- **A verification page** ("Additional verification required", "Verify you are human", a checkbox or a puzzle) appears often for browsers that read quickly. Stop reading this source. Passing it is the person's to do, and it is the expected kind of block: keep one `problem` item open, "Indeed is asking for a human check".

## Running a search

A search line such as `"product owner" · Leeds · within 15 miles · posted in the last 7 days` becomes:

- the term in the **what** box, with its quotation marks
- the place in the **where** box
- **Date posted:** Last 24 hours, Last 3 days, Last 7 days or Last 14 days. Pick the smallest that covers the time since this search last ran
- **Remote**, where the search line asks for it
- **Sort by: date**. The default is relevance

Read the filters back from the page afterwards and check they match the search line.

The same search can usually be opened directly by address: `q` carries the term, `l` the place, `fromage` the number of days (`1`, `3`, `7`, `14`), and `sort=date` sorts by date. These may change, so the check against the page still applies.

## The key

Each result has a job key: 16 letters and digits, carried as `jk=<key>` in the card's link. The posting's own address is `/viewjob?jk=<key>`.

Key: `indeed:<key>`, for example `indeed:4f2a9c1e7b3d5a60`.

**Sponsored** cards sometimes link through an advert address instead. If a card's key cannot be read from the list, open it, read the key from the posting's address, and then check `seen.csv` before reading further.

## What is new

- Sorting by date and a date filter both exist, so use both and stop at the first full page of known keys.
- A page holds about 15 results, with page links at the bottom.
- Sponsored cards are not in date order. Check their keys, but do not count them when deciding whether a page is all known.
- Indeed gathers postings from many employers' own sites, so the same job often also turns up from another source. The same-job check catches it after opening.

## Reading one posting

Selecting a card shows the posting beside the list; `/viewjob?jk=<key>` shows it on its own page.

- Take: title, company, place, the work-mode label if shown, pay only if the posting itself states it, the full description, and the closing date if one is given.
- **Pay marked as an estimate** by Indeed is not the employer's figure. Leave pay empty and note "pay not stated; Indeed estimates …" in the snapshot.
- **Posted** is shown as "Posted 3 days ago" or "Just posted": turn it into a date and mark it approximate. "30+ days ago" gives no date; leave it empty. "Active 2 days ago" is about the employer's account, not the posting.
- **"This job has expired"** means the posting is closed. Record it as `no-match` with that as the reason.
- An agency posting that hides the employer's name is still readable. Score it as it is and leave the company as the agency's name, noting that the employer is not named.

## How to apply

Look at the button; do not press it.

- **"Apply now"**, or a card labelled **"Easily apply"**: the application is made on Indeed. `apply_method` is `job-site`, and `apply_url` is the posting's address.
- **"Apply on company site"**: `apply_method` is `employer`. Leave `apply_url` as the posting's address; the apply stage follows it after the person has confirmed.

## Never do here

Do not press Apply, Save, "Not interested", "Report job" or any "Get new jobs by email" box. Do not sign in or create an account.

Open no more than about 40 postings on this site in one run, and no more than 300 pages in a day, with the pauses the README gives. If more are new, read the newest 40, say so in the stats, and leave the rest for the next run.

## If the page does not match

- **No `jk` key on the result cards:** the layout has changed. Stop the source and keep one `problem` item open with what you saw.
- **Every posting opens to a verification page:** the expected block described above. One `problem` item, not one per posting.
- **A different country's jobs come back:** the address on the `where:` line is wrong for this person. Raise a `problem` item; changing the source is theirs to approve.
