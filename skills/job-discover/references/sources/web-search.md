# A saved web search
- reads: the results of a web search, as a catch-all for postings the other sources miss
- access: public
- checked against the live site: not site-specific

This source is a net for what the named sources miss: a company not on the target list, a small board nobody thought of. Expect few results and little that is new. That is normal, not a fault.

## Getting there

The entry's `where:` line says `web search`, or names a search engine. Use the assistant's own web search tool if it has one. Otherwise use the named engine in the browser; if none is named, this source cannot be read: keep one `problem` item open asking the person which search engine to use.

## Running a search

A search line such as `"senior product manager" Berlin fintech job · past week` is typed as it stands, without the part after the dot, which is the date limit.

- Set the engine's own date limit to the past week, or the smallest window that covers the time since this search last ran, if it has one.
- Read the first 20 results and no further. Result pages beyond that are mostly aggregators repeating each other.

## The key

A result is a link to some other site. What the key is depends on where it leads:

| The link leads to | Key |
|---|---|
| A site with its own recipe, such as LinkedIn, Indeed, Greenhouse, Lever or Ashby | That recipe's key, worked out from the link as that recipe describes. This is what stops the same posting being read twice by two sources |
| A single posting on any other site | `web:` followed by the host and path, without `www.`, tracking parts or anything after `#`. For example `web:careers.acme.example/jobs/senior-pm` |
| A list of jobs, a search page on another site, an article, a salary page | Not a posting. Skip it and do not count it |

Only single postings count as postings seen.

## What is new

Web results are not in date order and carry no reliable dates. Rely on keys alone, within the 20 results.

## Reading one posting

Open the link.

- If it leads to a site with its own recipe, read the posting as that recipe describes, including its rules about what never to press. If that site needs a sign-in the person does not have, the posting is blocked.
- Otherwise take what the page gives: title, company, place, work mode, pay if stated, the full description, the closing date if stated.
- **An aggregator's copy of a posting**, on a site that only republishes other employers' jobs, is often shortened and often out of date. If it links to the original, follow that link once and read the original instead, using the original's key. If it does not, and the text is clearly cut short, treat it as blocked.
- Check the date on the page where there is one. A posting more than about two months old with no sign that it is still open is recorded as `no-match`, with "old posting, probably closed" as the reason.

## How to apply

As the page shows: `employer` when the application is on the employer's own site, `job-site` when it is made on the board that hosts the posting. Do not press the button to find out.

## Never do here

Do not sign up to any site a result leads to, and do not fill in "email me jobs like this" boxes.

## If the page does not match

- **The engine shows a "are you human" check:** stop this source and keep one `problem` item open. Passing it is the person's to do.
- **Every result is an aggregator list:** the search is too broad. Add a `question` item suggesting a narrower one; changing it is the person's call.
