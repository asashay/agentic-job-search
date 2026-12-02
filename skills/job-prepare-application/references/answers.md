# The application sheet

`jobs/<id>/answers.md` is the whole application on one page: which documents go with it, and an answer for every question on the form. It is what the person approves, what `job-apply` types into the form, and what the dashboard shows. If it is not on this sheet, it is not sent.

## Layout

```markdown
# Application · acme-senior-pm-payments
- version: 2
- drafted: 2026-12-03
- form: read on 2026-12-03 at https://job-boards.greenhouse.io/acme/jobs/4412
- resume: lena-fischer-resume.pdf, from resume.md
- cover letter: cover-letter.md, pasted as text

## Check these
- Years of product management: answered "9", counted from your dated roles (nine years and ten months). Your summary says about eight.

## Answers

### First name
Lena
- from: profile

### Will you now or in the future require sponsorship to work in Germany?
No
- from: standing answers (work authorisation: EU citizen)
- required · choice of: Yes, No

### Current company
Northwind Payments
- from: profile, your newest role
- note: the form fills this in from the resume file and gets it wrong. To be corrected when it is filled in

### Why do you want to work at Acme?
You are moving payouts from batch to instant, which is the change I led at Northwind for 4,000 merchants. I would like to do it again with a larger product.
- from: written for you from your profile and the posting. Yours to change
- required · up to 500 characters

## Declarations
- "I confirm that the information given is true and complete." A box to tick. Approving this application means you agree to it being ticked.

## Left for you
- Date of birth: the form requires it. You type it yourself when the form is filled in.

## Not answered
- Gender, ethnicity, veteran status: optional. Set to "I don't wish to answer".
- "Email me about other jobs at Acme": ticked by default on the form. It will be unticked.
- Cover letter: an optional box. Left empty.

## About the resume
- Moved first: instant payouts and merchant onboarding at Northwind.
- Reworded: "Own the merchant onboarding product" → "Own merchant onboarding, from sign-up to first payment".
- Left out: the reporting dashboard line at Globex.
- Nothing was added.

## Changes since version 1
- The answer to "Why do you want to work at Acme?" was shortened, as you asked.
```

- **`version`** is 1 the first time the sheet is put in front of the person, whether the job is ready or waiting for their answer. It goes up by one each time the sheet, the resume or the letter changes after that; everything changed in one go counts once. The job's inbox item, of whichever kind, carries the same number.
- **`form`** says when and where the form was read, or `not seen`, with the reason in a few words: `not seen (opens only after signing in)`.
- **Each question is a heading in the form's own words**, then the answer, then where it came from. An answer still open is written `(waiting for your answer)` and is not counted. Files are named on the header lines and have no entry of their own. The `cover letter` line says `cover-letter.md, pasted as text`, or `not written` with the reason: `not written (an optional box on the form; left empty)`, `not written (the posting does not ask for one; the form was not seen)`. Add `required`, and the kind of answer when it is not plain text: `choice of: …`, `up to 500 characters`, `number`, `date`, `file`.
- **A `- note:` line** under an answer holds what `job-apply` needs to know about that field and the person does not need to decide: that the form fills it in wrongly from the resume, or how the answer is fitted to the form, such as "100,000 euros" entered as "100000".
- **"Check these" comes first**, because it is what the person should read before anything else. It is for what they may want to change or decide: a count you made, a choice between options, something left out, an instruction on the form you did not follow. How an answer is fitted to the form's format is a `note`, not something to check. Leave the heading out when there is nothing; an application with nothing to check is the one that gets `suggested: approve`. A line the person has settled is taken off the sheet by whoever heard the answer, with a line in the log; that alone does not raise the version, since nothing that is sent has changed.
- **"Not answered"** holds what is on the form and deliberately left alone: optional questions about who they are, optional boxes and slots left empty, boxes the form ticks by default that will be unticked, and a file slot that only fills the form in.
- **"Not on their form"** is added by `job-apply` when the form turns out not to ask for something the sheet holds. Those entries are not sent.
- **The number of answers** in the item's summary counts the entries under "Answers".
- Leave out any other section that is empty.

When the form was not seen, the sheet still holds what almost every form asks: name, email, phone, where they live, links, the standing answers, and the documents, each under a plain heading such as "Name" or "Work authorisation". The usual headings are Name, Email, Phone, Where you live, Links, Work authorisation, Notice period and Pay expectation. A standing answer that is empty is left off and named under "Check these", as the main skill says. `job-apply` puts the form's own wording in and adds its other questions with the person there.

## Where each kind of answer comes from

| The form asks | Answer from | If it is not there |
|---|---|---|
| Name, email, phone, city, country, links | "Contact" in the profile | Ask |
| Current employer, current title | The newest role in the profile | Ask |
| Years of experience in something | Count from the dated roles in the profile, in whole years completed up to this month: nine years and ten months is 9. Every role of that kind counts, a junior or associate title included; a stretch with no role does not. The dated roles decide, not a round figure in the summary. Say how you counted under "Check these" if the roles and the summary disagree | Ask |
| "Do you have experience with X?" | Yes only if the profile shows it. No if the profile plainly rules it out. If something the person said recently points the other way, such as a note on another application, still answer from the profile and say so under "Check these" | Ask. Silence in the profile is not a no |
| A level: language fluency, seniority, a skill rated 1 to 5 | The level the profile states | Ask. Never pick a level for them |
| Work authorisation, visa sponsorship | `work authorisation` in the standing answers | Ask |
| Notice period, earliest start date | `notice period` in the standing answers; `timing` in the goal for a start date | Ask |
| Pay expectation, current pay | `pay expectation` in the standing answers. Current pay only if the standing answers hold it | Ask, giving the range the posting states if it states one. Never the pay floor from the goal, and never a figure worked out from it |
| Willing to relocate, to travel, to work on site | `relocation` in the standing answers; `where` and `work mode` in the goal | Ask |
| How did you hear about us? | Where the job was found: the `source` in the tracker, in plain words. For a job the person brought, ask | — |
| Have you worked here or applied here before? Do you know anyone here? | The profile and the tracker, if either says | Ask |
| A free-text question: why this job, why this company, a project they are proud of | Write it for them from the profile and the posting, as below | — |
| Gender, ethnicity, disability, veteran status, age band | "Prefer not to say", or the nearest option the form has. Leave it empty if there is no such option and the question is optional | If it is required and has no such option, ask |
| Date of birth, national ID or social security number, passport number, bank details, a photo | Nothing. List it under "Left for you" | — |
| References | Only people the profile names as references | Ask |
| Criminal record, health, anything else legally sensitive | Nothing from you | Ask, in the form's exact words |
| A box to tick: privacy notice, "the information is true", consent to keep their data | List it under "Declarations", in the form's exact words. It is ticked only after the person's yes to submitting | — |
| A box to tick: newsletters, job alerts, joining a "talent community" | Not ticked. If the form ticks it by default, list it under "Not answered" as to be unticked | — |

"Ask" means: in the conversation if the person is there; otherwise it is an open question on the job's `input` item.

**A standing answer is used as written.** If the form's options do not include it, such as a notice period of "three months" where the form offers "Immediately", "1 month" or "More than 1 month", choose the option that means the same and say which on the answer's `note` line. If two options could fit, say so under "Check these". If none means the same, ask.

## Free-text answers

Some questions want a few sentences: why this company, a product they shipped, how they handle disagreement.

- **Build the answer from the profile.** Pick the experience that fits the question and tell it briefly: what the situation was, what they did, what came of it, with the profile's own numbers.
- **Write as they would.** First person, plain, specific. No stock phrases.
- **Keep to the limit the form gives**, and under 120 words where it gives none.
- **Mark every one as written for them**, on its `from` line. They are the answers most worth the person's reading, and the dashboard shows them in full.
- **If the profile has nothing that fits**, do not invent a story. Ask: "Their form asks about a time you disagreed with an engineering lead. Which example would you use?"
- **If the profile holds the result but not the story**, such as one line saying what was launched and nothing on how it came about, the honest answer is thin. With the person there, ask for the two or three facts that are missing before writing it. Unattended, write what the profile supports and put it first under "Check these", saying what it lacks.

A question that asks for a choice only the person can make, such as "which of our products would you most like to work on?", is theirs to answer. Ask, and enter what they say in their own words, marked `from: you`. "Why do you want to work here?" is not of this kind: it is written for them from the profile and the posting, and is theirs to change.

## Declarations

A declaration is the person's own statement, so they see its exact words before it is ticked. Copy it from the form. If the form links to a longer text, such as a privacy notice, give the link.

Something that needs more than a tick is always "Left for you": typing their name as a signature, drawing a signature, accepting terms to create an account.

## When an answer changes later

An answer the person gives or corrects is written onto the sheet at once, with `from: you, on 2026-12-04`, and the version goes up. That includes an answer to a question the sheet showed as open: the sheet they saw with questions open was version 1, and with their answers on it, given in one go, it is version 2. The sheet has to match what is sent, to the word; `job-apply` records the application from it.
