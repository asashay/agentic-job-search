# Application forms

How application forms are laid out on the hiring systems most employers use, and how to work through one you have not met before. Two skills read this file: `job-prepare-application`, to read a form's questions ahead of time, and `job-apply`, to fill the form in.

Contents: [Reading a form ahead](#reading-a-form-ahead) · [Filling in any form](#filling-in-any-form) · [Greenhouse](#greenhouse) · [Lever](#lever) · [Ashby](#ashby) · [Forms behind an account](#forms-behind-an-account) · [LinkedIn Easy Apply](#linkedin-easy-apply) · [Indeed](#indeed) · [Anything else](#anything-else)

**What has been checked.** The layout of the Greenhouse, Lever and Ashby forms was read on the live sites on 2026-12-01, without typing anything. Filling in and submitting have not been tested on any site, and the notes on confirmation pages, LinkedIn, Indeed and account-based systems are written from general knowledge. Treat every note here as a starting point and believe the page in front of you over this file.

## Reading a form ahead

`job-prepare-application` reads the form so that every question has an answer before the person approves anything. It is reading only: nothing is typed, nothing is attached, and nothing is pressed that starts an application. A cookie banner that covers the form may be answered with the option that refuses everything optional; that starts nothing.

When the posting is on a job site and the form is on the employer's own, open the employer's address if the page shows it, as a link or as the address behind its "apply on company site" control. Do not press a button whose address cannot be read, on any site.

| Where the job is | Can the form be read ahead? |
|---|---|
| Greenhouse, Lever, Ashby | Yes. The form is on a public page; see each section below |
| A company's own careers page | Often. If the form is on the posting's page, or on a page linked from it, read it. If it sits in a frame from Greenhouse, Lever or Ashby, use that section |
| A system that asks for an account first, such as Workday | No. Write `form: not seen (opens only after creating an account)` |
| A job site's own apply flow, such as LinkedIn Easy Apply or Indeed | No. The questions appear only after pressing the button. Write `form: not seen (opens only after pressing Easy Apply)` |
| A job site's posting whose "apply on company site" button shows no address | No. Write `form: not seen (the employer's page is behind a button on the job site)` |

For each question, take: its wording, whether it is required, the kind of answer (text, long text, number, date, one choice, several choices, a file, a box to tick), any limit on length, and the options of a choice. A long list of options, such as every country, does not need copying; note what kind of list it is.

Also note what the page does that matters when filling it in: a field it fills from the resume, a box it ticks by default, a file slot that only fills the form in. These go on the sheet as notes.

Forms change. One read ahead is a good guide and not a promise, which is why `job-apply` reads the form again and compares.

## Filling in any form

The order that works on almost every form:

1. **Deal with what covers the page.** On a cookie banner, choose the option that refuses everything optional. Close chat windows and sign-up pop-ups.
2. **Read the whole form** before typing. Find every question, every file slot, every box, and the button that sends it. On a form with several pages, there is usually a row of steps at the top that says how many.
3. **Attach the resume first**, if there is a file slot for it. Many forms then fill some fields in by reading the file. Wait for that to finish.
4. **Go through every field from the top**, entering the sheet's answer or correcting what the form filled in.
5. **Leave the declarations for last.** They are ticked after the person's yes, immediately before the button that sends the form.
6. **Read every field back** from the page when you are done. Fields the person typed themselves are only checked for being filled.

Kinds of field, and what to watch for:

| Field | How to fill it | Watch for |
|---|---|---|
| Plain text | Type the answer | A limit on length. If the answer does not fit, stop; do not cut it yourself |
| A list you type into, which then offers matches | Type the first few letters, then choose the option that is exactly the answer | Pressing Enter too early picks the first match, which may be the wrong country or city |
| A drop-down or a set of buttons | Choose the option with the same meaning as the sheet's answer, and tell the person which when you ask about submitting | If no option means the same, or two could, stop and ask |
| Several choices | Tick each one on the sheet, and no others | Options already ticked |
| Place | Type the city and choose the suggestion that names the right city and country | A same-named city elsewhere |
| Phone | Choose the country first if there is a selector, then type the number without the country code. With no selector, type it as the sheet has it, country code included | The form adding the code twice |
| Date | Use the form's own format | Day and month the wrong way round |
| File | Attach the file the sheet names | The form taking only one type, or having a size limit. If your browser tool cannot attach a file, ask the person to attach it and tell them which |
| A box to tick | Tick it only if the sheet lists it under "Declarations", and only after the person has said yes to submitting | Boxes ticked by default for job alerts, newsletters or a "talent community": untick them |

**Questions about who the person is.** Many forms end with optional questions on gender, ethnicity, disability, veteran status or age. They are set as the sheet says, which by default is "prefer not to say" or the form's nearest option, such as "I don't wish to answer" or "Decline to self-identify".

**Checks for robots.** Most of these forms carry one. Often it stays out of sight and lets a real browser through. If it shows a puzzle or a box to tick, at any point, the person does it. Do not try it yourself, and do not reload the page to make it go away. A check that appears after the send button was pressed usually sends the form once it is solved; if the page instead shows the form again and says it still has to be submitted, press once more only on the person's word.

**Never used:** "Apply with LinkedIn", "Autofill with" another account, "Sign in with Google", "Save for later", "Join our talent community".

**The button that sends it** usually reads "Submit application", "Submit", "Send application" or "Apply". On a form with several pages the last page is often a review of everything entered, which is the best place to do the read-back.

## Greenhouse

- **Where the form is:** on the posting's own page, `https://job-boards.greenhouse.io/<company>/jobs/<number>`, below the description. One page. An "Apply" button near the top only scrolls down to it.
- **Reading it ahead:** the questions are also published as data. Open `https://boards-api.greenhouse.io/v1/boards/<company>/jobs/<number>?questions=true` and read `questions`: each has a `label`, `required`, and `fields` with a `type` (`input_text`, `textarea`, `input_file`, `multi_value_single_select`, `multi_value_multi_select`) and, for a choice, its `values`. `compliance` lists the optional questions about who the person is. This is quicker and more exact than reading the page. If it fails, read the page.
- **What it asks, usually:** first name, last name, email, country and phone; resume, with "Attach" or "Enter manually"; cover letter, the same two ways; then the employer's own questions, mostly lists you type into; then the optional questions (gender, ethnicity, veteran status, sometimes disability).
- **Resume and letter:** use "Attach" for the resume. For the letter, "Enter manually" opens a text box, which is where a letter is pasted.
- **The lists** open when clicked and narrow as you type. Choose the exact option.
- **The button:** "Submit application", at the bottom.
- **Robot check:** present on the page; usually out of sight.
- **Confirmation** (not checked): the page is replaced by a short thank-you message, and an email usually follows.
- **Account:** not needed. Ignore any offer to sign in to an applicant account to fill the form in faster.

## Lever

- **Where the form is:** on its own page, the posting's address with `/apply` on the end: `https://jobs.lever.co/<company>/<id>/apply`. One page. The posting page's "Apply for this job" button leads there.
- **Reading it ahead:** open the `/apply` page and read it. The data list does not carry the form's questions.
- **What it asks, usually:** resume or CV first, as a file, required; full name, as one field; email; phone; current location, which offers matches as you type; current company; links such as LinkedIn, GitHub and a portfolio; then the employer's own questions in blocks, which can be text, one choice or many boxes; sometimes a free "additional information" box, which is where a cover letter goes when there is no slot for one.
- **Cookie banner:** appears on first visit, with "Deny" and "Accept". Choose "Deny".
- **Attaching the resume** may fill in name, email, phone and company from the file. Check each.
- **The button:** "Submit application", at the bottom.
- **Robot check:** present on the page; it may show a puzzle when the button is pressed. The person does it.
- **Confirmation** (not checked): a page saying the application was submitted.
- **Account:** not needed.

## Ashby

- **Where the form is:** on the posting's "Application" tab, `https://jobs.ashbyhq.com/<company>/<id>/application`. The posting itself is on the "Overview" tab. One page, drawn by the page's own code, so wait for it to finish loading before reading.
- **Reading it ahead:** open the `/application` address and read the page. The data list does not carry the form's questions.
- **What it asks, usually:** at the very top, a file slot that offers to fill the form in from a resume; then name, as one field; email; resume, as a file; links; the employer's own questions, which may be Yes and No buttons, text boxes or long text; then optional questions about who the person is, each with "I prefer not to answer".
- **Two file slots:** the one at the top only fills the form in. The one labelled "Resume" is what is sent. Attach to the "Resume" slot; if you use the top one as well, check every field it filled.
- **The button:** "Submit Application", at the bottom.
- **Robot check:** present on the page; usually out of sight.
- **Confirmation** (not checked): a message on the same page saying the application was submitted.
- **Account:** not needed.

## Forms behind an account

Some systems make every applicant create an account with that employer before the form appears. Workday is the commonest; others include SuccessFactors, Taleo and iCIMS. Not checked on any live site.

- **Creating the account and signing in are the person's.** Stop at the sign-in page, say that this employer needs an account, and wait. They choose the password and keep it; it goes nowhere in the workspace.
- **A code sent by email** to confirm the address is theirs to enter.
- **Expect several pages:** personal details, experience, questions, voluntary disclosures, review. "Save and continue" moves on without sending anything.
- **Expect the resume to be read into the experience section.** That section then holds each job as separate fields, and is often wrong. Correct every job to match the resume: employer, title, dates, description.
- **Expect questions the sheet does not have**, since the form could not be read ahead. Each goes to the person as it comes up, and onto the sheet.
- **The last page is a review.** Do the read-back there.

## LinkedIn Easy Apply

Not checked on the live site. The person is told about the site's terms before this is used at all; see `job-apply`.

- **Where the form is:** a window that opens over the posting when "Easy Apply" is pressed. The person must be signed in.
- **Several short steps**, moved through with "Next": contact details, already filled in from the account; resume, chosen from files stored on the account or attached; the employer's questions; then "Review".
- **Check what the account filled in**: the email, the phone number and which resume is selected. Attach the prepared file; do not send whichever resume was used last.
- **"Follow <company>"** is ticked by default at the end. Untick it.
- **The button:** "Submit application", on the review step. "Next" and "Review" send nothing.
- **Closing the window** part-way asks whether to save the application. Choose "Discard".

## Indeed

Not checked on the live site. The person is told about the site's terms first.

- **"Apply now"** opens Indeed's own steps, which need the person signed in: contact details, resume, the employer's questions, review. **"Apply on company site"** leaves Indeed; when applying, follow it and treat what opens as its own form. When reading ahead, open it only if its address can be read without pressing.
- **Indeed keeps a resume on the account** and offers it first. Attach the prepared file.
- **Indeed may add its own questions**, such as qualifications it has guessed from the posting. They are questions like any other: on the sheet, or asked.
- **The button:** "Submit your application", on the review step.

## Anything else

For a form on a system not listed here, use [Filling in any form](#filling-in-any-form) and go slowly: one page at a time, reading before typing.

- If you cannot tell which button sends the application, ask the person before pressing anything.
- If the page behaves in a way you cannot make sense of, such as fields that empty themselves or a page that keeps reloading, stop and say so. The person can fill in that form by hand from the sheet, and it is recorded as applied by them.
- If a system turns out to be common for this person's employers, say so; notes for it can be added to this file.
