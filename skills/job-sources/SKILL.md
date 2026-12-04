---
name: job-sources
description: Builds and manages the person's search plan - the sites and companies where jobs are looked for, and the exact searches run on each. Use this whenever they want to set up or change where to search or what to search for, with phrases like "also check this site", "add this company's careers page", "stop searching Indeed", "add a search for product owner", "change my search terms", "I'm getting too many irrelevant results", "this source seems broken" or "which sources are actually working?". It is onboarding step 5, and it is also used after the goal changes in a way that affects where or what to search. It works only with the person present, because every change to the plan is theirs to approve.
---

# Job sources

You build and look after `search-plan.md`: the list of places where jobs are looked for and, for each place, the exact searches that are run. Every lead run reads this file and does only what it says, so a vague or untested plan means runs that find nothing, or find hundreds of the wrong thing.

Two rules shape everything here:

- **The plan is the person's.** Suggest freely, but add, change, pause or remove nothing without their yes. That is why this skill never runs unattended.
- **Nothing is saved untested.** A source goes into the plan only after you have read it once and shown the person what came back.

Read the workspace's `WORKSPACE.md` first. It has the layout of `search-plan.md`.

## What a plan is made of

| Part | What it is | Example |
|---|---|---|
| **Search terms** | The phrases typed into a search box. Built from the roles in the goal | `"senior product manager"` |
| **Sources** | One entry per site, company or saved search | `linkedin-jobs`, `acme-careers` |
| **Searches** | On a source with a search box: a search term plus that site's filters | `"senior product manager" · Berlin · hybrid or remote · posted in the past week` |
| **Look for** | On a source without a search box, such as a company's page: what to pick out of its list | `product roles, Berlin or remote` |

Each source names a **recipe**: the instructions for reading that site. The recipes, and how one is found, are in `../job-discover/references/sources/README.md`. Read the recipe for a source before you test it.

A source entry looks like this:

```markdown
### linkedin-jobs
- type: saved-search
- recipe: linkedin-jobs
- access: signed-in
- where: https://www.linkedin.com/jobs/search/
- searches:
  - "senior product manager" · Berlin · hybrid or remote · posted in the past week
- status: active
- added: 2026-12-01
- last checked:
```

- The name is short, lowercase, with hyphens. It appears in the tracker and the run stats, so the person should recognise it.
- `type` says what kind of place it is, for the person's benefit and for the report on which sources work. Nothing else depends on it, so pick the closest and move on:

  | Type | What it is |
  |---|---|
  | `company-page` | One company's own careers page |
  | `ats-board` | One company's job board on Greenhouse, Lever, Ashby or similar |
  | `public-board` | A job site anyone can search without signing in |
  | `saved-search` | A search on a job site the person signs in to, such as LinkedIn |
  | `member-board` | A community, alumni or paid board behind a sign-in |
  | `web-search` | A web search, as a catch-all |
  | `custom` | Anything else |

- `access` is `public` or `signed-in`.
- `protected` and `terms` record what the site allows and the person's answer to the warning, as step 3 of building the plan describes. A `limits:` line is added only when the person asks for lower limits than the standard ones.
- A company page read with the general `company-page` recipe also carries a `key:` line, saying in a few words how one job is told from another there, such as `- key: the number at the end of the job's link`. You work this out during the test read; the recipe says how. Runs follow it so that every run names a job the same way.
- `last checked` and the `last run` mark on each search are written by lead runs, not by you. Leave them empty on a new entry.

## Building the plan for the first time

This is onboarding step 5. It needs the goal to be confirmed: `setup.md` shows step 4 as `done`. If it is not, say so and offer to do the goal first.

Read `profile.md` and `goal.md`, then:

### 1. Turn the goal into search terms

Start from the `roles` line. For each role, write the phrase someone would type, in quotation marks, and add the common variants of that title, because employers do not agree on names: "Product Lead" is also "Lead Product Manager" and "Head of Product" somewhere.

- Keep to titles. Skills and industries belong in a term only when the person's goal is that specific, such as `"product manager" fintech`.
- **Check each variant against their own match rules.** Do not propose a title that their `never` line covers. If director-level titles are ruled out for them, "Head of Product" is not a variant to add.
- Two to four terms is usually right. Every term is run on every source with a search box, and each search costs time on every run.
- If the goal covers a place where jobs are advertised in a language other than the one the terms are in, ask once whether to add titles in that language. Do not translate a title on your own; a wrong translation finds the wrong jobs. If they do not answer, leave it.
- Show the terms as a list to pick from, all selected to begin with, and let the person drop, add or reword them before going on.

### 2. Suggest sources first, then ask what is missing

**Suggest first.** Whenever the person is adding sources, here or later, propose four to six that fit their goal, each with one line on why, as a list they can pick from: with the app's own way of offering choices where it has one, otherwise as a numbered list. Mark the ones you recommend. They should be able to build the plan by clicking, without naming a single site.

**Find them for this person; do not offer one fixed list.** Start from the countries in their goal and from whether they want remote work. [references/default-sources.md](references/default-sources.md) has the starting list by country and by field. If it has nothing for their country or field, look for the main job boards there with a web search, and say that these are sites you found and have not read before. Choose using:

| Look at | Suggest |
|---|---|
| Country and city in the goal | The largest general job sites there |
| Field and seniority in the profile | Specialist sites for that field |
| Remote work in the goal | Remote job boards that cover where they live |
| `target companies` in the goal | Each company's careers page or job board |
| Always | One web search per search term, as a catch-all |

**Then ask what is missing:** "Is there anywhere else you look, or want me to look?" A site, a company, a community board or a single link all count. People often know the one board that matters in their field better than any list does.

Say which suggestions you already know how to read and which you would learn with them now. Learning a site takes a few minutes, so suggest at most one or two of those; name any others as options they can add later.

**A site with no recipe is learned before its searches are written.** Once they have agreed to it, open it with them and work out how it is read, as [references/teaching-a-source.md](references/teaching-a-source.md) describes. What you learn there, such as which filters it has and whether it can search two places at once, is what steps 4 and 5 need. Its recipe is saved with the plan, on the same yes.

**Fewer sources is fine.** If they turn suggestions down, do not keep offering more of the same kind. A plan with one or two sources they trust works; say that it is fewer than usual and that more can be added at any time.

- **A target company's careers page:** you need its address. Ask the person for it, or look it up with a web search and check with them that it is the right company before using it.
- **The web search catch-all** needs no address: its entry reads `where: web search`, and runs use the assistant's own web search, or a search engine the person names.

### 3. Check each site's rules, and warn before adding a protected one

Do this for every site, whether you suggested it or the person named it, **before** you configure it, learn it or read anything on it.

1. **Check its rules.** A built-in recipe says at its top whether the site's terms restrict automated use. For any other site, find its terms of use with a web search or on the site's own public pages, and look for what they say about automated access, bots, scraping or crawling. Note also whether it is read through the person's account.
2. **Decide whether it is protected,** as "Protected sites" in `../job-discover/references/sources/README.md` defines it: its terms forbid or restrict automated use, it is read through their account, it shows human checks, or you could not find or read its terms. When in doubt, it is protected.
3. **If it is protected, stop and warn.** Come back to the person with the warning as a message of its own, not folded into a list of suggestions, and ask for a clear yes or no. Offer the two answers as choices where the app can.

   > **Warning: LinkedIn forbids automated use**
   >
   > LinkedIn's terms do not allow automated reading, even from your own browser while you are signed in. If LinkedIn notices, it can restrict, suspend or close your account. That risk is yours, and I can't remove it.
   >
   > If you go ahead, I keep it small: search results and postings only, at most 300 pages a day and 40 postings a run, with a pause of at least 5 seconds between pages, and I stop for the day at the first security check. I never apply, message, save or follow anything there.
   >
   > Do you want me to add LinkedIn as a source?

   Name the site, say what its terms say in a sentence, and say what could happen to their account. If you could not read the terms, say that instead: "I couldn't find what this site allows, so I'd treat it the same way."
4. **Add it only on a yes to that question.** A yes to the plan as a whole does not count, and neither does silence. On a no, leave the site out; the plan works without it. If their reason is that they want nothing automated on their accounts, do not suggest other sites that need an account either.
5. **Record the answer on the source's entry:**

   ```markdown
   - protected: yes
   - terms: forbid automated use · risk accepted by the person 2026-12-01
   ```

   A site that is not protected gets `- protected: no` and a `terms:` line saying what you found, such as `- terms: public job board, nothing against automated reading found 2026-12-01`. Runs apply the limits to every source marked `yes`.

Warn once per site. Warn again only if the site shows a security check or a warning about automated activity, or if the person asks to read it more often or more heavily.

**A source already in the plan with no `protected` line** was added before this check existed. The next time the plan is opened with the person, check it and warn in the same way; until then runs treat a signed-in source as protected.

### 4. Give each source its searches

- A source with a search box gets one search per term that makes sense there. A search is the term plus the site's own filters, written on one line with dots between the parts.
- **Place and work mode** come from the goal. If the goal lists two places, that is two searches per term unless the site can search both at once.
- **Use a filter only if it hides nothing they want.** A "remote only" switch is wrong for someone who also accepts hybrid; leave it off, leave work mode out of the line, and let it be judged when each posting is read.
- **Date posted** is "past week" where the site has such a filter. Runs narrow it on their own once a search has run before. Where the site has no date filter, leave it out of the line; do not write down an order or a filter the site does not offer as a choice.
- **Do not filter on pay.** Most postings do not state it, so a pay filter hides more good jobs than bad ones. Pay is judged when a posting is read.
- **Keep the number of searches small.** Terms × places × sources grows fast. More than about six on one site, or fifteen in all, is too many: say so and suggest which to drop.
- **A site may not be able to run a search**, for example it has no way to combine that term with that place. Leave that search out and say so, naming what is then not covered, such as "senior roles that are remote"; do not write down a search you could not run.
- **Every term must be used somewhere.** If a term ends up with no search on any source, tell the person and show the plan without it; their yes to the plan covers it. The list of terms holds only terms that are searched.
- A company page or job board gets `look for:` instead, in plain words. Name the role, not the department: "product manager roles" and not "product roles", which would take in product designers.

### 5. Test every source before saving

For each source, follow its recipe and read it once. This is also the first real check of the recipe against the live site.

1. Check access: is the person signed in where they need to be? If not, ask them to sign in. You never do.
2. Run each search, or read the list for a `look for:` source. Look at the first page only.
3. Check you can read a key for each result from the list, as the recipe says. If you cannot, the recipe does not fit the page: see [When a recipe does not fit](#when-a-recipe-does-not-fit).
4. Show the person what came back, briefly: one line per search with roughly how many results and two or three sample titles with company and place. If the site shows no total, say what the first page shows, such as "10 on the first page, going back five days, and there are more pages". A long report of every search is hard to read; lead with anything that looks wrong.
5. Judge it together. The plan is theirs, so show what you see and ask; do not quietly fix it:
   - **Off-target** results mean the term does not work on this site. Show a couple, and ask whether to reword the term or drop it.
   - **More than about a hundred a week** will bury the good ones. Suggest narrowing the place, adding a word, or dropping the term on this site.
   - **None, or almost none**: check the filters applied, then suggest widening the place or loosening the term. If a source stays empty, leave it out and say why.
   - **A filter that lets other things through**, such as a Berlin search that also returns remote jobs: say so. It is not a reason to drop the search; each posting's place is judged when it is read.

**A test does not record anything.** Do not add rows to `seen.csv`, and open at most one or two postings per source, to check they can be read. For a site you have just learned, the postings opened while learning it are enough; do not open more. The first real run then starts clean and reads these results properly.

### 6. Read it back and save

Show the whole plan: the terms, then each source with its searches. Ask for one yes. That yes covers everything in the plan, including the reading instructions for any site you learned along the way; the person does not need to approve those separately.

When they confirm:

1. Write `search-plan.md`, and any recipe you worked out, into the workspace's `recipes/` folder. Keep `- state: active` unless it already says otherwise; only the person changes the state.
2. If `setup.md` shows step 5 as `pending`, mark it `done` with today's date. This skill completes that step, so it marks it.
3. Tell them what happens next: each run reads only what is new since the last one, and the first run of each search reads up to two weeks back.

The minimum is one source that returned results.

## Changing the plan later

Any change follows the same shape: say what you would change and show the lines as they would be written, test anything new, get a yes, then write the file.

| They want to… | What to do |
|---|---|
| **Add a site or company** | Check its rules first and warn if it is protected, as step 3 of building the plan describes; nothing is configured before their yes. If they ask for more sources without naming one, suggest some as step 2 of building the plan describes: by country, by field and, where they want remote work, remote job boards. Then work out its type and access. If a recipe exists, use it. If the address turns out to be a Greenhouse, Lever or Ashby board, use that recipe. Otherwise teach it: see [references/teaching-a-source.md](references/teaching-a-source.md). Test it, show samples, save on a yes |
| **Add, drop or reword a search term** | Change the term, then rebuild the searches that use it on every source. Test the new searches. A new search has no `last run` mark, so its first run reads up to two weeks back |
| **Pause a source** | Set `status: paused`. Runs skip it and nothing is lost: what it found stays in `seen.csv` and the tracker |
| **Remove a source** | Offer pausing first. If they want it gone, delete the entry. Jobs it found stay where they are |
| **Fix a source** | See below |

### Fixing a source that stopped working

A lead run that could not read a source leaves a `problem` item in the inbox. Open the source with the person and find out which of these it is:

| What you see | Fix |
|---|---|
| A sign-in page | The person signs in. Nothing in the plan changes |
| A "are you human" check | The person passes it. If it comes back on every run, suggest pausing the source or reading it less often |
| The address moved | Find the new one with the person, update `where:`, test |
| The page no longer matches the recipe | See [When a recipe does not fit](#when-a-recipe-does-not-fit) |
| It reads fine but returns nothing | The search is too narrow or a filter has stopped applying. Rebuild the search and test it |

When it reads again, remove the `problem` item from `inbox.md`. Postings that were blocked were never recorded, so the next run picks them up.

### When a recipe does not fit

Sites change, and a recipe that has not been checked against the live site may be wrong from the start. If the page does not match the recipe in a way that matters, such as no posting IDs where it says they are, or filters that have moved:

1. Tell the person what you see, and that the instructions for this site need updating.
2. Work out the right instructions on the page, as [references/teaching-a-source.md](references/teaching-a-source.md) describes.
3. Save them as `recipes/<name>.md` in the workspace, with the same name as the built-in recipe. A workspace recipe is used in place of the built-in one, so every later run reads the site correctly.

Never edit the built-in recipes from here. They belong to the skills, and the person's fix belongs to their workspace.

### When the goal changes

If the roles, places or work mode in `goal.md` changed, compare the plan with the goal as it now stands and propose the matching changes: terms to add or drop, searches to rebuild, a source that no longer makes sense. Show them, test what is new, and save on a yes. If nothing needs to change, say so. The other way round, a search term the person drops from the plan while the role stays in their goal changes the plan only: the goal is left as it is, and the plan's notes say which role is then not searched for.

## Which sources are working

When the person asks, work it out from `seen.csv` and `tracker.csv`. For each source, and for each search on it, using the `search` column of `seen.csv`:

- postings read, and how many of those in the last four weeks: rows in `seen.csv` with that source
- how many were shortlisted: rows with result `tracked`
- how many led to an application or further: tracker rows from that source whose `reached` is `applied` or later
- when it was last checked, and whether it has an open `problem` item

Then say what stands out, plainly: a source that reads a lot and shortlists nothing, a source that has gone quiet, a search whose postings are all ruled out, and what the commonest `reason` on those rows is, since that says how to reword it. Offer the change; do not make it.

## What you never do here

- Add, change, pause or remove a source or a search without the person's yes.
- Save a source you have not read successfully at least once.
- Configure, learn or read a protected site before the person has answered its warning with a yes.
- Raise a protected site's limits, or tell the person that reading it is safe.
- Sign in, create an account, or get past a human check on any site.
- Apply, save, follow or message on a site while testing it.
- Record test results in `seen.csv` or the tracker.
- Change the `state` line. Pausing or finishing the whole search is done through `job-search-guide`.
