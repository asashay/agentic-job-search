# A company's job board on Ashby
- reads: one company's public job board hosted by Ashby
- access: public
- checked against the live site: 2026-11-30, on one company board. The data list and the addresses were checked; the visible page was not, because it only appears in a real browser

## Getting there

`https://jobs.ashbyhq.com/<company>`, where `<company>` is the short name on the source's `where:` line.

The visible page is built by the browser after it loads. A web fetch tool sees only "You need to enable JavaScript to run this app", which is not a block: use the data list below, or open the page in the browser.

No sign-in is expected. A page that asks for one is blocked: raise a `problem` item.

## Running a search

There is no search to run. The entry carries `look for:`, for example `look for: engineering manager roles, remote in Europe`.

**Preferred: read the board's data list.** Ashby publishes every open job on a board at one address:

`https://api.ashbyhq.com/posting-api/job-board/<company>`

It returns every open job in one go, each with `id`, `title`, `location`, `department`, `team`, `employmentType`, `workplaceType`, `isRemote`, `publishedAt`, `jobUrl` and `applyUrl`. Adding `?includeCompensation=true` adds the pay details where the company publishes them. Decide from title and place which rows fit `look for:`; only those count as postings seen.

**Otherwise: read the visible page in the browser.** Jobs are listed by department with filters for team, place and kind of contract. This layout was not checked when the recipe was written, so trust what the page shows.

## The key

Each job's address is `https://jobs.ashbyhq.com/<company>/<id>`, where the ID is a long code of letters, digits and hyphens. It is `id` in the data list.

Key: `ashby:<id>`.

## What is new

- **From the data list:** every job carries `publishedAt` as a date and time. Skip anything published before this source was last checked, as well as any known key.
- **From the visible page:** rely on keys alone.
- The whole list comes in one read, so no stopping rule is needed. Only unknown keys are opened.

## Reading one posting

Open the job's own page (`jobUrl`) in the browser. If the data list carries the job's full description, that is enough to read it without opening the page; this was not checked when the recipe was written, so make sure the text is complete before relying on it.

- Take: title, the place, workplace type, kind of contract, pay if the company publishes it, the full description, and the closing date if stated.
- The company is the board's company.
- The posting date is `publishedAt`. It is exact.

## How to apply

The application form is at the posting's address followed by `/application` (`applyUrl` in the data list). `apply_method` is `employer`, and `apply_url` is that address. Record it; do not open the form during discovery.

## Never do here

Do not open, fill in or submit the application form.

## If the page does not match

- **The data list address returns an error:** read the visible page in the browser for this run and say so in the stats. If it fails again on the next run, raise a `problem` item.
- **The board address shows no jobs at all:** the company may have moved to another system. Raise a `problem` item.
