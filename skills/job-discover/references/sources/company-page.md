# A company's own careers page
- reads: any company careers page that has no recipe of its own
- access: public
- checked against the live site: not site-specific. Every company's page is different, so this recipe is a method, not a map

## Getting there

Use the address on the source's `where:` line. No sign-in is expected. A page that asks for one is blocked: raise a `problem` item.

**First, check what is behind the page.** Many careers pages are a front for a job-board system. If the job links lead to `greenhouse.io`, `lever.co` or `ashbyhq.com`, or the list sits in a frame from one of them, the board has its own recipe, which reads faster and gives real posting IDs. During setup, `job-sources` switches the entry to that recipe. During a run, read the page with this recipe as it stands and add a `question` item suggesting the switch; the search plan is the person's to change.

## Running a search

There is usually no search worth using. The entry carries `look for:` instead of `searches:`, for example `look for: product manager roles, Berlin or remote`.

- Find the full list of open jobs. It may be behind "View all jobs", spread over pages, or split by department or place. Read all of it.
- If the page has its own filters for team or place, use them to shorten the list. Check that the filtered list still includes a job you would expect to see.
- Decide from each row's title and place whether it fits `look for:`. Only those rows are counted as postings seen. A row whose title could be relevant counts; when unsure, include it.

## The key

In order of preference:

1. **An ID in the job's link**, such as a number or code at the end of the address. Key: `<source name>:<id>`, using the source entry's own name, for example `acme-careers:8841`.
2. **The job's link**, when it is stable and has no ID: the address without tracking parts (anything after `?` that starts `utm_`, `ref`, `source` or `gh_src`, and anything after `#`). Key: `<source name>:<path of the link>`.
3. **Neither**, for jobs listed as plain text: company, title and place, in lowercase with hyphens. Key: `<source name>:acme-senior-product-manager-berlin`.

Whichever is used, use the same one every run for this source, or everything is read again as if it were new. The choice is written on the source entry's `key:` line when the source is set up. If an entry has no `key:` line, use the first of the three that the page allows and say which in the run's notes; a run does not edit the search plan.

This recipe serves many companies, which is why its keys start with the source's name and not the recipe's.

## What is new

Most company pages show no dates and cannot be sorted. Read the whole list, up to 200 rows, and rely on keys alone. Company lists are short, so this is cheap.

If rows do show a posted date, skip anything dated before this source was last checked, as well as any known key.

## Reading one posting

Open the job's own page.

- Take: title, place, work mode, pay if stated, the full description, the closing date if stated, and the name of anyone it says to contact.
- The company is the one whose page this is, unless the posting says it is for a subsidiary or a client.
- A posting that opens as a PDF is readable if its text can be read. If it cannot, it is blocked.
- A page that shows a title and "apply to find out more" with no description is thin, not blocked. Score it as it is, with the missing parts noted.

## How to apply

The application is on the employer's own site: `apply_method` is `employer`. `apply_url` is the address of the posting's "Apply" link if it can be read from the page without pressing it; otherwise the posting's own address.

## Never do here

Do not start an application, join a "talent community", subscribe to alerts or fill in any form.

## If the page does not match

- **The list is empty and used to have jobs:** a company that had twelve openings rarely has none. More likely the page moved or loads differently. Raise a `problem` item for the source.
- **The address no longer leads to a careers page:** raise a `problem` item. Finding the new address is done with the person.
- **Keys cannot be made stable**, for example links that change on every visit: say so in a `problem` item. Until it is fixed, fall back to company, title and place.
