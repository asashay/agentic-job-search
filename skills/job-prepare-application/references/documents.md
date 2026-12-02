# The resume and the cover letter

Both are written for one posting, from one profile. The reader is someone at the employer with a stack of applications and a minute for each. The person they describe has to recognise every line as true.

## What tailoring may and may not do

| May | May not |
|---|---|
| Put the roles, projects and results that matter to this posting first within each section | Add an employer, a role, a project, a result or a number that is not in the profile |
| Reword a line using the posting's term for the same thing: "merchant onboarding" as "customer activation" when that is what it was | Use the posting's term for something the person did not do |
| Shorten or drop lines that do not bear on this job | Drop a whole role, or change a date, so that a gap disappears |
| Order the skills by what the posting asks for | List a skill the profile does not have, or claim a level it does not state |
| Rewrite the summary for this job | Change a job title to match the posting. Titles are what the employer will check |
| Write in the posting's language, if the profile says the person is fluent or native in it | Translate into a language the profile does not show them writing in. Use the profile's language and say so under "Check these" |

**Numbers are copied, never rounded up.** "Cut time-to-first-payment from 9 days to 2" stays exactly that.

**Gaps are left as they are.** A stretch of time with nothing recorded is not explained, filled or hidden. If a form asks about it, that is a question for the person.

**Missing requirements are not written around.** If the posting requires something the evaluation lists as a gap, the resume does not hint at it. The person can speak to it in an interview; a document that implies it is a false claim with their name on it.

## The resume

`jobs/<id>/resume.md`:

```markdown
# Lena Fischer
Berlin, Germany · lena.fischer@example.com · linkedin.com/in/lenafischer

## Summary
Two or three sentences for this job: what they do, how long, and the part of their work this employer cares about most.

## Experience
### Senior Product Manager · Northwind Payments
2022-03 to now · Berlin
- The line that matters most to this posting first.
- Results with their numbers, as the profile gives them.

### Product Manager · Acme Software
2019-06 to 2022-02 · Berlin
- …

## Skills
The posting's requirements they meet first, then the rest.

## Education
## Languages
```

- **Contact details** come from the profile: name, where they live, email, phone if given, links. Nothing else personal: no date of birth, photo, marital status or nationality, unless the profile holds it because the person asked for it to be kept.
- **Every role in the profile appears**, newest first, with its title and dates unchanged. Older roles can shrink to one line.
- **Up to five lines for recent roles**, and only as many as the profile holds. Lead each with what was done and end with what came of it.
- **No more than two pages**, roughly 700 words. A resume is as long as the profile supports and is never filled out to reach a length: if the profile holds 180 words of experience, the resume is short. A summary is two or three sentences, or fewer if they ask.
- **Plain layout.** Headings, lines and dates. No tables, columns, icons or rating bars; application systems read plain text best.
- **Keep their wording** where a line already says it well. The profile holds their own phrases for a reason.

## The cover letter

`jobs/<id>/cover-letter.md`. Write one only when it is wanted; the main skill says when.

- **150 to 250 words, three short paragraphs.** If the person asks for it shorter, go as short as they ask.
  1. Which job, and the one reason this person fits it, stated plainly.
  2. Two pieces of evidence from the profile, each tied to something the posting asks for.
  3. Anything practical worth saying, such as when they can start or that they are already in the city, and a plain close.
- **In their voice.** First person, plain words. Read "In my words" in `goal.md` and their achievements in the profile, and write the way they talk. No "I am thrilled", no "passionate", no "dynamic". If they would not say it across a table, it does not go in.
- **About the employer, say only what the posting says.** Do not praise a culture, a product or a mission you know nothing about, and do not bring in facts about the company from anywhere else.
- **Address it to a person only if the posting names one.** Otherwise "Hello," is enough.
- **Do not repeat the resume**, apologise for a gap, or mention pay.
- **If the posting asks for something in the letter**, such as a start date or an answer to a question, it goes in the first paragraph.

## The file that is sent

Forms take a file, usually a PDF. The text of record is `resume.md`; the file is a copy of it for sending.

1. Make `jobs/<id>/<first name>-<last name>-resume.pdf` from `resume.md`, with whatever document tools you have. A `.docx` instead, if the form takes only that.
2. Its text must be exactly the text of `resume.md`. Simple, readable formatting; nothing added.
3. Name it on the application sheet, on the `resume` line.
4. A cover letter is pasted as text where the form has a box for it. Make a file for it, in the same way, only where the form takes a file and nothing else.

If you cannot make such a file here, write `not made yet` on the sheet's `resume` line and say so under "Check these". The file is then made when applying, or the person exports it themselves. Never attach the `.md` file to a form.

**Their own file.** When the standing answers say `resume: my own file`, with the file's path in the workspace's `documents/` folder, that file is attached unchanged and no `resume.md` is written. Read the file once, so the letter and the answers agree with it, and say under "Check these" if it and the profile disagree on a date or a title.

## Listing what changed

The application sheet carries a short account of the resume, because the person will not compare two documents line by line:

- what was moved first
- each line that was reworded, as before and after
- what was left out
- the sentence "Nothing was added."

That sentence has to be true. Check it before writing it.
