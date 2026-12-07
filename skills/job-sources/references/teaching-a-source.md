# Teaching a source

Use this when the person names a site that has no recipe, or when a recipe no longer fits the page. You work the instructions out on the live page, with the person there, and save them as a recipe in their workspace so every later run can follow them.

The result is two things: a recipe file in the workspace's `recipes/` folder, and a source entry in `search-plan.md` that names it.

## Before you start

- **Is it really a new kind of site?** Look at where the job links lead. If they go to `greenhouse.io`, `lever.co` or `ashbyhq.com`, use that recipe. If it is one company's careers page with no search, `company-page` usually covers it. Teach only what the built-in set does not.
- **Does it restrict automated use?** Check its policy and, if it does, give the warning from step 3 of the main skill before reading anything. Go on once the person has said they accept the risk.
- **Does it need a sign-in?** If so, the person signs in first.
- **Is it a job source at all?** A site that only lists other sites' jobs with shortened text is a poor source. Say so and suggest the original instead.

## Work through the page

Open the site with the person and answer these in order. Each answer becomes one section of the recipe; the headings are in `../../job-discover/references/sources/README.md`.

1. **Getting there.** What address shows the job list or the search? What does the page look like when signed out or blocked?
2. **Running a search.** Is there a search box? Which filters exist for place, work mode and date posted, and what are their exact names? Can the list be sorted by newest? If there is no search, how is the full list reached?
3. **The key.** Look at several results. What in each one stays the same from visit to visit and is different for every posting? Best is an ID in the link. Next best is the link itself, without tracking parts. Last is company, title and place. Check your answer: reload the page and confirm the same posting gives the same key.
4. **What is new.** Sorted by newest, with dates, with both, or with neither? How many results does a page hold? This decides which stopping rule a run uses; the rules are in `../../job-discover/SKILL.md` under "When to stop reading a search".
5. **Reading one posting.** Open one or two. Is the whole text showing, or is part behind a "show more" or a sign-in? Where are the place, the work mode, the pay and the closing date, when given? How is the posting date written?
6. **How to apply.** Is the application made on this site or on the employer's own? How can that be told without pressing the button?
7. **Never do here.** Which buttons would change something: save, apply, follow, alerts? List them by the names the page uses.
8. **If the page does not match.** What would show that the page has changed: no IDs where they should be, an empty list, a sign-in wall?

Open as few postings as it takes to answer: one or two is usually enough. This is a test, so nothing goes into `seen.csv`. If something the recipe needs was not on the pages you saw, such as what a blocked posting looks like, write "not seen on <date>" for it instead of describing what you expect.

## Write the recipe

Save it as `recipes/<name>.md` in the workspace, using the headings from the recipes README. Keep it short and concrete: the names of things as the page shows them, one example of a key, and what you actually saw today.

Put the date in the header:

```markdown
# Alumni job board
- reads: the members' job board at alumni.example.edu
- access: signed-in
- checked against the live site: 2026-12-01, with the person, during setup
```

The recipe key prefix is the recipe's name, so a posting there is `alumni-board:<id>`.

**Write only what you saw.** If the site had no date filter, say it has none. Do not describe a feature you expect a site like this to have.

## Add the source entry

```markdown
### alumni-board
- type: member-board
- recipe: alumni-board
- access: signed-in
- where: https://alumni.example.edu/jobs
- searches:
  - "product manager" · any location
- status: active
- added: 2026-12-01
- last checked:
```

Use `type: custom` only when none of the named types fits.

## Show it working, then save

Draft the recipe in the conversation first; it is saved only once it has been shown to work. Follow the draft once, exactly as written, as a lead run would: get the list, read the keys, open one posting. If you had to do something the draft does not say, it is incomplete: fix it first.

Show the person the results, not the instructions: a few sample jobs, and one sentence on how you will read the site. They are approving a source, not reviewing a recipe.

Save both files on the person's yes. While the plan is first being built, that is the one yes for the whole plan; later, it is their yes to adding this source.

## Fixing a built-in recipe

When a built-in recipe has gone stale, do the same walk-through, starting from the built-in file and correcting what has changed. Save the result as `recipes/<same name>.md` in the workspace. Runs look in the workspace first, so the corrected one is used from then on. Tell the person the fix is local to their workspace.
