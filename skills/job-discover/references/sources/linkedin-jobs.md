# LinkedIn job search
- reads: the job search on linkedin.com
- access: signed-in
- checked against the live site: not yet. Written from general knowledge of the site; the first test read is the real check

LinkedIn's terms restrict automated reading, even in your own session, and the account at risk is the person's. They were warned and said yes when the source was added. This is a protected site: keep to the daily limit and the pauses under "Protected sites" in the recipes README.

## Getting there

`https://www.linkedin.com/jobs/search/`

- **Signed in:** the top bar shows the person's own photo and a "Me" menu.
- **Signed out:** the page offers "Sign in" and "Join now". LinkedIn still shows a cut-down job search to signed-out visitors, with shortened postings. Treat that as not signed in: skip the source and keep one `problem` item open, "sign in to LinkedIn".
- **A security check** ("Let's do a quick security check", a puzzle, a request for a code): stop reading this source at once. The person handles it.

## Running a search

A search line such as `"senior product manager" · Berlin · hybrid or remote · posted in the past week` becomes:

- the term in the **title, skill or company** box, with its quotation marks
- the place in the **location** box
- **Date posted:** Past 24 hours, Past week or Past month. Pick the smallest that covers the time since this search last ran
- **Remote:** On-site, Hybrid, Remote. Tick the ones the search line names
- **Sort by:** Most recent

After setting them, read the filter chips back from the page and check they say what the search line says. A filter that silently did not apply gives a list that looks right and is not.

The same search can usually be opened directly by address, which avoids clicking through the filters: `keywords` and `location` carry the term and the place, `f_TPR` the date window (`r86400` a day, `r604800` a week, `r2592000` a month), `f_WT` the work mode (`1` on-site, `2` remote, `3` hybrid, comma-separated), and `sortBy=DD` sorts by most recent. These are not documented by LinkedIn and may change, so the check against the filter chips still applies.

## The key

Every result card links to `/jobs/view/<number>/`. That number is the posting's ID. When a card is selected, the same number also appears in the page address as `currentJobId`.

Key: `linkedin-jobs:<number>`, for example `linkedin-jobs:3791234567`.

Read the IDs of a whole page of cards from the list before opening anything.

## What is new

- Sorting by most recent and a date-posted filter both exist, so use both and stop at the first full page of known keys.
- A page holds about 25 results, and the list loads as you scroll, so scroll to the end of a page before deciding it is all known.
- Cards marked **Promoted** are adverts and are not in date order. Check their keys like any other, but do not count them when deciding whether a page is all known.
- The same job is often listed more than once under different IDs. The same-job check catches these after opening.

## Reading one posting

Selecting a card shows the posting beside the list; `/jobs/view/<number>/` shows it on its own page. Either is fine.

- The description is cut short until **"…more"** or **"See more"** is pressed. Press it; the posting has not been read in full until the whole text is showing.
- Take: title, company, place, the work-mode label, pay if a range is shown, the full description, and the closing date if one is given.
- **Posted** is shown as "2 days ago" or "1 week ago". Turn it into a date and mark it approximate.
- **"Meet the hiring team"**, when shown, names who posted it. Keep the name in the snapshot. It is not a contact.
- **"No longer accepting applications"** means the posting is closed. Record it as `no-match` with that as the reason; do not shortlist it.
- Applicant counts, "actively recruiting" badges and "you'd be a top applicant" lines are not part of the posting. Ignore them.

## How to apply

Look at the button; do not press it.

- **"Easy Apply"**: the application is made on LinkedIn. `apply_method` is `job-site`, and `apply_url` is the posting's own address.
- **"Apply"** with an arrow leaving the site: the application is on the employer's page. `apply_method` is `employer`. Pressing the button is what reveals the address, and it also tells LinkedIn the person started an application, so leave `apply_url` as the posting's address. The apply stage follows it when the person has confirmed.

## Never do here

Do not press Save, Easy Apply, Apply, Follow, Connect, Message, "I'm interested", "Set alert" or the control that hides a job. Do not open the company's people pages or anyone's profile. Read the search results and the postings, nothing else.

Open no more than about 40 postings on this site in one run, and no more than 300 pages in a day, with the pauses the README gives. If more are new, read the newest 40, say so in the run's stats, and leave the rest for the next run; they are not recorded, so they will be picked up.

## If the page does not match

- **No cards link to `/jobs/view/…`:** the layout has changed. Do not guess a key from something else. Stop the source and keep one `problem` item open: "LinkedIn's job list no longer matches the recipe", with what you saw.
- **Postings open but the description stays cut off:** treat each as blocked. If that happens while signed in, it is unexpected: raise a `problem` item with the count and one example link.
- **The list is empty where it used to return results:** more likely a filter that did not apply than a market with no jobs. Check the filter chips, then report it as a `problem` if they are right.
