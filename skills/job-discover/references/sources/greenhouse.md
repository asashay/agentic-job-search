# A company's job board on Greenhouse
- reads: one company's public job board hosted by Greenhouse
- access: public
- checked against the live site: 2026-11-30, on three company boards, by reading the public pages. Whether an ID stays the same over months was not checked

## Getting there

`https://job-boards.greenhouse.io/<company>`, where `<company>` is the short name on the source's `where:` line. The older address `boards.greenhouse.io/<company>` forwards to it.

Some companies forward the board to their own careers site, and link each job there with the posting's ID carried as `gh_jid=<number>` in the address. That is still a Greenhouse board: the IDs and the data list below work the same.

No sign-in is expected. A page that asks for one is blocked: raise a `problem` item.

## Running a search

There is no search to run. The entry carries `look for:`, for example `look for: product manager roles, remote or New York`.

**Preferred: read the board's data list.** Greenhouse publishes every open job on a board at one address:

`https://boards-api.greenhouse.io/v1/boards/<company>/jobs`

Opened in the browser or with a web fetch tool, it returns every open job in one go, each with `id`, `title`, the place under `location.name`, `first_published`, `updated_at` and `absolute_url`. Decide from the title and place which rows fit `look for:`; only those count as postings seen.

**Otherwise: read the visible page.** Jobs are grouped by department, 50 to a page, with page buttons at the bottom. Rows show title and place only. The page has Department and Office filters; use them if they map cleanly onto `look for:`, and read every page of what is left.

## The key

The number at the end of each job's address: `…/<company>/jobs/<number>`, the `id` in the data list, or the `gh_jid` value on a company's own site. They are the same number.

Key: `greenhouse:<number>`, for example `greenhouse:5490494008`.

## What is new

- **From the data list:** every job carries `first_published`. Skip anything first published before this source was last checked, as well as any known key. Do not use `updated_at` for this: boards re-stamp many jobs at once, so it says nothing about what is new.
- **From the visible page:** there are no dates and no sorting, so rely on keys alone and read the whole filtered list. A "New" tag on a row is a hint, not a rule.
- Nothing here needs a stopping rule: the whole list comes in one read, and only unknown keys are opened.

## Reading one posting

Open the job's own page, or read its full text from the data list by adding `?content=true` to the list address, which adds each job's description under `content`.

- Take: title, the place, work mode if the text states it, pay if stated, the full description, and the closing date if stated.
- The company is the board's company.
- `first_published` is the posting date, and it is exact, not approximate.

## How to apply

The application form is on the posting's own page, below the description. `apply_method` is `employer`, and `apply_url` is the posting's address (`absolute_url` in the data list).

## Never do here

Do not fill in or submit the application form on a posting page. Do not sign up for job alerts.

## If the page does not match

- **The data list address returns an error:** fall back to the visible page for this run and say so in the stats. If it fails again on the next run, raise a `problem` item.
- **The board address leads somewhere with no jobs:** the company may have moved to another system. Raise a `problem` item; finding the new board is done with the person.
- **Zero jobs where there used to be many:** check the visible page before believing it, then raise a `problem` item.
