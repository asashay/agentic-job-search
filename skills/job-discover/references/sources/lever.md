# A company's job board on Lever
- reads: one company's public job board hosted by Lever
- access: public
- checked against the live site: 2026-11-30, on one company board, by reading the public pages. Whether an ID stays the same over months was not checked

## Getting there

`https://jobs.lever.co/<company>`, where `<company>` is the short name on the source's `where:` line.

No sign-in is expected. A page that asks for one is blocked: raise a `problem` item.

## Running a search

There is no search to run. The entry carries `look for:`, for example `look for: design roles, London or remote`.

**Preferred: read the board's data list.** Lever publishes every open job on a board at one address:

`https://api.lever.co/v0/postings/<company>?mode=json`

It returns every open job in one go, each with `id`, the title under `text`, the place under `categories.location`, the team and the kind of contract under `categories`, `workplaceType`, `createdAt`, `hostedUrl` and `applyUrl`. Decide from title and place which rows fit `look for:`; only those count as postings seen.

**Otherwise: read the visible page.** All jobs are on one page, grouped by team. Rows show title, workplace type, kind of contract and place. The page can be narrowed by adding `?location=`, `?team=`, `?commitment=` or `?workplaceType=` to the address, using the values its own filter menus show.

## The key

Each job's address is `https://jobs.lever.co/<company>/<id>`, where the ID is a long code of letters, digits and hyphens. On the visible page each row also carries it. It is `id` in the data list.

Key: `lever:<id>`, for example `lever:3f1c2a9e-5b7d-4e21-9c0a-6d8f1b2e4a77`.

## What is new

- **From the data list:** every job carries `createdAt`, written as a count of milliseconds, not as a date. Turn it into a date before comparing. Skip anything created before this source was last checked, as well as any known key.
- **From the visible page:** there are no dates and no sorting, so rely on keys alone.
- The whole list comes in one read, so no stopping rule is needed. Only unknown keys are opened.

## Reading one posting

Open the job's own page (`hostedUrl`). The data list carries the job's description as plain text (`descriptionPlain`, with `additionalPlain` and the `lists` of requirements); this was seen on one board on 2026-12-01. That is enough to read the posting without opening the page, as long as the text is complete.

- Take: title, the place, workplace type, kind of contract, pay if stated, the full description, and the closing date if stated.
- The company is the board's company.
- The posting date is `createdAt`. It is exact.

## How to apply

The application form is at the posting's address followed by `/apply` (`applyUrl` in the data list). `apply_method` is `employer`, and `apply_url` is that address. Record it; do not open the form during discovery.

## Never do here

Do not open, fill in or submit the application form.

## If the page does not match

- **The data list address returns an error:** fall back to the visible page for this run and say so in the stats. If it fails again on the next run, raise a `problem` item.
- **The board address returns "not found":** the company may have moved to another system. Raise a `problem` item.
- **Zero jobs where there used to be many:** check the visible page before believing it, then raise a `problem` item.
