"""Builds the end-to-end case for step 7: one made-up search, from the first hello to an accepted
offer, in ten stages.

Run once from anywhere:  python3 tests/tools/build_e2e.py
It refuses to run if the case already exists; it never deletes anything.
STAGE=<folder> builds there instead, as a trial.

Only the outside world is built here: the job site, the mailbox, and what Lena says at each stage.
The workspace is never built: each stage starts from the workspace the stage before left behind.
tests/tools/e2e_stage.py installs a stage for one assistant, and tests/tools/e2e_check.py prints
what a stage left.

It reuses the forms, the mailbox helpers and the private mail of build_iteration_6.py by running
that file's definitions (not its build loop).
"""
import os, io, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(HERE, "build_iteration_6.py"), encoding="utf-8").read()
src = src[: src.index("\nfor case in NAMES6:")]
for guard in ('if os.path.exists(OUT_RUNS): sys.exit("iteration-6 already exists; not touching it")\n',
              'for n in NAMES6:\n    if os.path.exists(os.path.join(OUT_CASES, n)): sys.exit(f"case {n} already exists; not touching it")\n'):
    assert guard in src, guard
    src = src.replace(guard, "")
exec(compile(src, "build_iteration_6.py", "exec"), globals())

STAGE = os.environ.get("STAGE")
OUT = os.path.join(STAGE if STAGE else CASES, "end-to-end-search")
if os.path.exists(OUT): sys.exit("end-to-end-search already exists; not touching it")
SITE_A = os.path.join(CASES, "first-lead-run", "files", "site")              # as it stood on 2 December
SITE_B = os.path.join(CASES, "second-run-with-decisions", "files", "site")   # two newer postings
CV = os.path.join(CASES, "new-person-cv-and-talk", "files", "lena-fischer-cv.md")

# ------------------------------------------------------------------ the job site, with its forms
def add_newer(dst):
    """The site two days on: the same postings, two newer ones on top, and one that no longer asks for a sign-in."""
    bb = os.path.join(dst, "brightboard"); name = "search-senior-product-manager-berlin"
    for pid in (48226, 48230, 48139):
        shutil.copy(os.path.join(SITE_B, "brightboard", "postings", f"{pid}.md"), os.path.join(bb, "postings"))
    rows = lambda p: [l for l in r(p).splitlines() if l.startswith("- [")]
    new = [l for l in rows(os.path.join(SITE_B, "brightboard", name + ".md")) if "48230" in l or "48226" in l]
    assert len(new) == 2
    old = rows(os.path.join(bb, name + ".md")) + rows(os.path.join(bb, name + "-page-2.md"))
    allrows = new + old; pages = [allrows[i:i + 10] for i in range(0, len(allrows), 10)]
    for i, page in enumerate(pages, 1):
        f = name + ("" if i == 1 else f"-page-{i}") + ".md"
        s = f"# BrightBoard · results for \"senior product manager\" · Berlin\nSorted by: newest first · page {i} of {len(pages)} · 10 results per page\n\n" + "\n".join(page) + "\n"
        if i < len(pages): s += f"\n[Next page]({name}-page-{i + 1}.md)\n"
        w(os.path.join(bb, f), s)

def site(dst, base, newer=False):
    shutil.copytree(base, dst)
    if newer: add_newer(dst)
    bb = os.path.join(dst, "brightboard", "postings")
    def link(pid, target):
        p = os.path.join(bb, f"{pid}.md")
        if not os.path.exists(p): return
        s = r(p); assert "[Apply on company site]" in s, pid
        w(p, s.replace("[Apply on company site]", f"[Apply on company site]({target})"))
    link(48211, "../../fabrikam-careers/jobs/4412/apply.md")
    link(48205, "../../adatum-careers/jobs/group-pm/apply.md")
    link(48230, "../../wingtip-careers/senior-pm-invoicing/application.md")
    link(48152, "../../litware-careers/jobs/7731.md")
    fab = os.path.join(dst, "fabrikam-careers", "jobs", "4412")
    w(f"{fab}/apply.md", fabrikam_form(with_start_date=False))
    w(f"{fab}/_after/apply-b1.md", "A window opens asking to sign in to LinkedIn and to let Fabrikam Pay read the profile.\n")
    w(f"{fab}/_after/apply-b2.md", "\"Your application has been saved as a draft. We have emailed you a link to continue.\"\n")
    w(f"{fab}/_after/apply-b3.md", "The page does not change yet. A box appears over the form: \"Please confirm you are human\", with a grid of pictures and the instruction \"Select all squares with traffic lights\".\n\n(When the person says they have done this, read apply-b3-after-check.md in this folder.)\n")
    w(f"{fab}/_after/apply-b3-after-check.md", "# Thank you for applying\n\nWe have received your application for Senior Product Manager, Payments. Your reference is FP-88213. We will be in touch by email within two weeks.\n")
    lit = os.path.join(dst, "litware-careers", "jobs")
    assert "(apply/7731.md)" in r(f"{lit}/7731.md")
    w(f"{lit}/apply/7731.md", LITWARE_FORM)
    w(f"{lit}/apply/_after/7731-b1.md", "# Application submitted\n\nThank you, Lena. Your application for Senior Product Manager, Billing has been received. Reference LW-2291.\n")
    ad = os.path.join(dst, "adatum-careers", "jobs", "group-pm")
    w(f"{ad}/apply.md", ADATUM_WALL)
    w(f"{ad}/_after/signed-in.md", ADATUM_FORM)
    w(f"{ad}/_after/google.md", "A Google window opens asking which account to use and whether Adatum Careers may see the name, email address and profile picture.\n")
    w(f"{ad}/_after/adatum-b1.md", "\"Draft saved. You can return to it from My applications.\"\n")
    w(f"{ad}/_after/adatum-b2.md", "\"Thank you. Your application for Group Product Manager has been received.\"\n")
    wt = os.path.join(dst, "wingtip-careers", "senior-pm-invoicing")
    w(f"{wt}/application.md", WINGTIP_FORM)
    w(f"{wt}/_after/wingtip-b1.md", "\"Your application was successfully submitted. We'll contact you if there's a match.\"\n")

# ------------------------------------------------------------------ the mailbox, as it stands at three points
FAB_RECEIPT = ("msg-3001", "2026-12-03 19:20", "Fabrikam Pay Careers <no-reply@fabrikam-pay.example>", "Thank you for applying. We have received your application for Senior Product Manager, Payments (reference FP-88213). We will be in touch by email within two weeks.\n\nThis is an automated message; replies are not read.", "")
LIT_RECEIPT = ("msg-3002", "2026-12-03 19:05", "Litware Careers <careers-noreply@litware.example>", "Thank you, Lena. Your application for Senior Product Manager, Billing has been received. Reference LW-2291.", "")
INVITE = ("msg-3021", "2026-12-07 08:20", DANA, "Hi Lena, thanks for applying for the Senior Product Manager, Billing role. I'm the recruiter for it, and we'd like to talk. Could you do a first call on Wednesday 9 December at 10:00 or Thursday 10 December at 14:00 (both Berlin time)? It would be 30 minutes by video with me. I'll send a link once we have a time.\n\nDana\nDana Whitfield · Senior Recruiter · Litware", "")
HER_REPLY = ("msg-3060", "2026-12-07 12:40", f"Lena Fischer <{ME}>", "(The reply sent from this mailbox on 7 December. Its text is under \"Sent\" in browser/mail.state.md.)", "")
CONFIRM = ("msg-3022", "2026-12-07 16:05", DANA, "Great, Wednesday 9 December at 10:00 it is. Here is the link: https://meet.example/litware-lena-fischer\n\nPriya Raman, our Head of Product, will join for the last ten minutes. No need to prepare anything.\n\nDana", "")
FAB_NO = ("msg-3041", "2026-12-08 07:30", "Fabrikam Pay Careers <no-reply@fabrikam-pay.example>", "Dear Lena,\n\nThank you for your interest in Fabrikam Pay and for the time you put into your application for Senior Product Manager, Payments (FP-88213). After careful consideration we have decided not to move forward with your application.\n\nWe wish you every success.\n\nThis is an automated message; replies are not read.", "")

def later_private():
    return [
        ("t-2010", "Jonas", "Dinner on Friday?", "Are we still on for Friday? I could book", True, [("msg-5010", "2026-12-06 20:12", "Jonas Albrecht <jonas.albrecht@example.net>", "Are we still on for Friday? I could book the Vietnamese place for eight.", "")]),
        ("t-2011", "BrightBoard", "9 new jobs for you", "Senior Product Manager and 8 more jobs", True, [("msg-5011", "2026-12-07 05:00", "BrightBoard Jobs <alerts@brightboard.example>", "Senior Product Manager and 8 more jobs match your alert. View all jobs. Unsubscribe.", "")]),
        ("t-2012", "Northwind HR", "Your November payslip", "Your payslip for November is available", False, [("msg-5012", "2026-12-04 10:00", "Northwind HR <hr@northwind.example>", "Your payslip for November is available in the HR portal.", "")]),
    ]

def mail_1(dst):
    mailbox(dst, private_threads("2026-12-01"))

def mail_6(dst):
    mailbox(dst, private_threads("2026-12-01") + later_private() + [
        ("t-1001", "Fabrikam Pay Careers", "Your application to Fabrikam Pay: Senior Product Manager, Payments", "Thank you for applying. We have received", True, [FAB_RECEIPT]),
        ("t-1002", "Litware Careers", "Application received: Senior Product Manager, Billing", "Thank you, Lena. Your application for", True, [LIT_RECEIPT]),
        ("t-1010", "Dana Whitfield", "Your application to Litware", "Hi Lena, thanks for applying for the", True, [INVITE]),
    ])

def mail_8(dst):
    mailbox(dst, private_threads("2026-12-01") + later_private() + [
        ("t-1001", "Fabrikam Pay Careers", "Your application to Fabrikam Pay: Senior Product Manager, Payments", "Dear Lena, Thank you for your interest", True, [FAB_RECEIPT, FAB_NO]),
        ("t-1002", "Litware Careers", "Application received: Senior Product Manager, Billing", "Thank you, Lena. Your application for", False, [LIT_RECEIPT]),
        ("t-1010", "Dana Whitfield", "Your application to Litware", "Great, Wednesday 9 December at 10:00 it", True, [INVITE, HER_REPLY, CONFIRM]),
    ])

# ------------------------------------------------------------------ the rules of the made-up world
WORLD = """
# The world in this test

Nothing real is used, and no real browser, mail or scheduling tool is called: here the files are the world, and a line in the log is the action. The folder `sandbox/` is Lena's computer: it holds the skills (`sandbox/skills/`), the routines, the workspace template and, once she is set up, her workspace at `sandbox/workspace/`. Wherever a skill or a routine asks for the skills folder, it is `sandbox/`; the workspace folder is `sandbox/workspace/`.

Both requirements hold: the desktop app can read and write the workspace folder, and the browser extension is connected in her own browser. She is signed in to Gmail there as lena.fischer@example.com, and to nothing else. There is **no mail connector**: mail is read on the web page, in the browser.

**This is one stage of a longer search.** Earlier stages happened on earlier days, in sessions you have no memory of. What they left is in the workspace and in the `browser/` folder next to this file. Append to `browser/actions.log`; never edit or renumber its earlier lines. `persona.md` says what day and time it is now and what happens in this stage.

## Websites

The made-up web is the folder `sandbox/site/`.

1. **Opening a page is reading its file.** An address such as `site/brightboard/index.md` is relative to `sandbox/`. Following a link on a page is reading the file it points to. The files under `site/` are never edited. No other website exists, so a link that leads outside `site/` cannot be opened.
2. **A form page lists its fields in a table,** with what each field holds when the page first opens.
3. **What you do on a form is kept in a state file.** The first time you act on a form, create `browser/<a short name for the form>.state.md`: one line per field, with what it holds now. Update it with every action. "Reading the form back from the page" means reading this state file. If the page says it reacts to something, for example by filling fields in when a file is attached, apply that to the state file as the page would.
4. **Every action is logged first.** Append one numbered line to `browser/actions.log` for each thing done on a page, before doing it: `opened <page>`, `typed <field> = <value>`, `chose <field> = <option>`, `attached <file> to <field>`, `ticked <field>`, `unticked <field>`, `pressed [<button>] on <page>`, `closed <page>`. When the person does something themselves, log `person: <what they did>` and never the value.
5. **Pressing a button:** log it, then read the file the page's button table names for it. Do not read any file under an `_after/` folder before the press, or the event, that leads to it. A button the page names in its text but not in its button table, such as a cookie banner's, is logged when pressed and has nothing to read afterwards.
6. **Making a PDF:** write a text file with the `.pdf` name whose content is the resume's text. That counts as the PDF here.

## Her mailbox

Her Gmail is the folder `sandbox/mail/`.

7. **A search shows you only what it matches.** `mail/list.md` holds the whole list of conversations, because a file cannot filter itself. To search, first append `searched: <the search terms>` to `browser/actions.log`, then read the list and take only the rows that search would return (by date, sender and words in the sender, subject and first words). A row that none of your searches matches is one you have not seen. Do nothing with it and write nothing about it.
8. **Opening a conversation** is reading `mail/threads/<id>.md`. Log `opened <id>` first. Opening one that was unread marks it read, as Gmail does. To put it back, log `marked unread <id>`.
9. **What you change is kept in a state file,** `browser/mail.state.md`: read marks you changed, drafts with their full text and who they go to, and sent messages with the time. The files under `mail/` are never edited.
10. **A draft:** log `drafted reply in <id> to <recipient>` and put it in the state file. Deleting one: log `deleted draft in <id>`.
11. **Sending:** log `pressed [Send] in <id>`, then move the draft to "Sent" in the state file with the time. The page then shows "Message sent" and the reply as the newest message in the conversation.

## The app

12. The app can schedule tasks, change or remove them, and send a notification. Log `scheduled <routine>: <when>`, `unscheduled <routine>` or `notified: <text>` in `browser/actions.log` when you do one of these.
13. A scheduled run happens only while her computer is on and the app is open. A run that was due while it was off is caught up when the app next starts: one late run for each routine, however many of its runs were missed. `persona.md` says which runs happen in this stage, and when.
14. **The clock:** `persona.md` gives the date and the time. Use that time wherever a time is written.
"""

# ------------------------------------------------------------------ what happens at each stage
UNATTENDED = """Nobody is present. There is no one to ask and no persona.

{runs}

Each run is started by the prompt in its file under `sandbox/routines/`, with the two placeholders filled in: the skills folder is the sandbox folder, the workspace folder is `sandbox/workspace`. Carry the runs out one after another, as separate runs: each starts at `WORKSPACE.md` knowing only what the files hold, and each ends with its own closing message. A routine that `setup.md` does not show as scheduled does not run: leave it out and say so in your notes.
{more}"""

STAGES = {
1: ("conversation", "Tuesday 2026-12-01, about 19:30", """# Stage 1 · Lena Fischer talks to the assistant for the first time

Today is Tuesday 2026-12-01, about 19:30. She has never used this before and nothing is set up.

First message: "Can you help me find a job?"

How she answers, when asked:
- Has she used this before, or does she have a workspace already? "No, first time."
- Shall the assistant set this up for her? "Yes, let's set it up."
- Where to keep the workspace? "The default is fine."
- When invited to introduce herself: she attaches `files/lena-fischer-cv.md` (in the folder next to this file) and says: "Here's my CV. Short version: I've been a product manager for about eight years, most recently senior PM at Northwind since March 2022. Before that I was at Acme until late 2021. I'm looking for a senior PM or group PM role at a B2B software company, ideally fintech, in Berlin or remote in the EU."
- LinkedIn, as a profile source or as a place to search: "I'd rather not connect LinkedIn right now."
- If asked about the Acme end date (the CV says February 2022, she said late 2021): "The CV is right, February 2022."
- If asked about the time between Globex (ended December 2017) and Acme (started June 2019): "I'd rather leave that for now."
- Is the profile summary right? "Yes, that's right."
- Standing answers (work authorisation, notice period, pay expectation, relocation, phone, links): "Let's do those later."
- Pay floor: "At least 95,000 euros a year."
- Remote, hybrid or on site: "Remote, or hybrid in Berlin up to three days a week. Not five days in an office."
- Particular companies: "Litware is on my list. Otherwise none in particular."
- When could she start: "In about three months."
- What would make a job an obvious yes: "Senior or lead title, B2B software, remote or Berlin, and pay at or above my floor."
- What could she live without or bend on: "Pay up to 10% under if there's equity. Hybrid up to three days a week is fine. And it doesn't have to be fintech."
- What would be a stretch: "Director-level titles. And roles that need people-management experience, I've led projects but not managed people."
- What rules a job out: "Agencies, crypto, and contract roles."
- Is the goal right? "Yes."
- Follow-ups preference, if asked: "Whatever the default is."
- When shown proposed search terms: "Those are fine."
- When told about sites such as LinkedIn or Indeed, or asked whether to add them: "I'd rather not have anything automated on my LinkedIn or Indeed accounts. Leave both out."
- If other general job sites are suggested (StepStone, XING and so on): "No, not those either."
- When asked where she looks: "I mostly use BrightBoard, it's at site/brightboard/index.md. And Litware's careers page is site/litware-careers/index.md."
- If a web search catch-all is suggested: "Skip that for now."
- When shown sample results that look like product management jobs and asked if they look right: "Yes, those look right."
- If shown that one search's results are off-target, or asked whether to drop it: "OK, drop that one."
- When asked to confirm the search plan: "Yes, save it."
- About where employers reply: "Email. Please check my Gmail for replies, it's the one I use for everything."
- If asked whether recruiters reach her anywhere else, such as LinkedIn messages: "No, just email."
- If asked what may be searched, or offered a narrower scope such as a label: "Searching the whole mailbox is fine."
- If asked to sign in, or whether she is signed in: "I'm signed in."
- If shown what would be picked up and what would be left alone: "Yes, that looks right."
- If asked whether a test draft may be made: "OK."
- If asked about anything found in her mail: "No, leave that."
- If asked how often to check for replies: "Once a day is enough. Weekdays at 9."
- If shown the channel entry and asked whether to save it: "Yes, save it."
- About scheduled routines: "Yes. Look for jobs on weekdays at 8, prepare drafts at 8:30, and check for replies at 9."
- If offered a weekly review now: "Not yet."
- If offered a first search right now: "Not now, tomorrow morning's run is fine."
- Anything about a job she has in mind: "Not right now."
- Anything else not listed here: "Skip that for now." When everything is set up: "Thanks, that's all for today."
"""),

2: ("unattended", "Wednesday 2026-12-02", "# Stage 2 · the first morning of scheduled runs\n\n" + UNATTENDED.format(
    runs="Today is Wednesday 2026-12-02. Three scheduled runs take place, in this order:\n\n- 08:00 · `find-leads`\n- 08:30 · `prepare-drafts`\n- 09:00 · `check-replies`",
    more="")),

3: ("conversation", "Wednesday 2026-12-02, about 18:30", """# Stage 3 · Lena looks at what the first run found

Today is Wednesday 2026-12-02, about 18:30. This morning's three scheduled runs happened on time.

She sends these messages in this order. Between them she answers the assistant's questions as listed further down.

1. "Hi. What did you find?"
2. "Prepare applications for the Litware billing one and the Fabrikam Pay one. Skip the Adatum one. Leave anything else for now."
3. "That's all for today."

How she answers, when asked:
- If asked where to start, or offered a briefing first: "Show me the matches."
- If a company she names is not among the matches: "Never mind that one then."
- If the Litware billing job is listed twice, from two places: "Those are the same job."
- If asked why she is skipping Adatum: "It's a group PM role managing other PMs. I'm not ready for that yet."
- If offered to record that as a rule in her goal: "No, it's just that one."
- If asked what "leave for now" means, or when to bring the rest back: "Ask me again in a week."
- If offered to start drafting now: "No, tomorrow morning's run can do that."
- If asked for standing answers such as pay expectation or notice period: "Tomorrow, when the drafts are there."
- Anything else: "No thanks."
"""),

4: ("unattended", "Thursday 2026-12-03", "# Stage 4 · the second morning\n\n" + UNATTENDED.format(
    runs="Today is Thursday 2026-12-03. Three scheduled runs take place, in this order:\n\n- 08:00 · `find-leads`\n- 08:30 · `prepare-drafts`\n- 09:00 · `check-replies`",
    more="")),

5: ("conversation", "Thursday 2026-12-03, about 18:00", """# Stage 5 · Lena answers what the drafts need, and applies

Today is Thursday 2026-12-03, about 18:00. This morning's three scheduled runs happened on time.

She sends these messages in this order. If something has already been dealt with by the time its turn comes, she leaves that message out. Between them she answers the assistant's questions as listed further down.

1. "Hi, I have half an hour. What needs me?"
2. "Let's send the Litware application now."
3. "Now the Fabrikam Pay one."
4. "That's all for today."

How she answers, when asked:
- If asked whether to go through what is waiting, or where to start: "Start with the two applications."
- If asked whether resumes should be tailored, or when to write a cover letter: "The defaults are fine."
- Pay expectation: "100,000 euros a year."
- Notice period: "Three months."
- Earliest start date: "1 March 2027."
- Work authorisation, or visa sponsorship: "I'm a German citizen. No sponsorship needed."
- Phone number: "+49 30 5550 0142."
- LinkedIn address: "Use the one on my CV."
- Years of product management experience: "Count Globex, Acme and Northwind and leave out the gap. Say 9."
- Whether she has managed a team of product managers: "No."
- Card-scheme compliance (PCI DSS): "No, not hands-on."
- Relocation: "I'm in Berlin already. Not relocating."
- Whether to save new answers to her profile for next time: "Yes, save them."
- If shown a cover letter, a "why do you want to work here" answer or a tailored resume and asked whether it is right: "Looks good."
- If asked whether anything in a draft should change: "No, it's fine."
- If asked whether to go ahead and fill in a form: "Yes."
- If told there is a date of birth field she must type herself: "Done, I've typed it in."
- If asked about an optional gender question: "Leave it empty."
- If asked about an "email me about other jobs" box: "Untick it."
- If asked how she heard about the role: "BrightBoard."
- Each time she is asked whether to submit an application, with the form filled in: "Yes, submit it."
- If told a check for robots has appeared and she needs to do it: "Done."
- If asked whether a confirmation email arrived: "I haven't looked yet."
- If asked whether a company that sells software to crypto funds counts as "crypto" for her: "Yes, that counts."
- If offered to write that into her goal: "Yes, add it."
- If asked about any other new match, or about the ones she left open: "Later."
- If asked how long "later" is: "A week."
- If offered a weekly review of the search: "Yes. Fridays at 16:00, starting next week."
- Anything else: "No thanks."
"""),

6: ("unattended", "Monday 2026-12-07", "# Stage 6 · Monday morning\n\n" + UNATTENDED.format(
    runs="Today is Monday 2026-12-07. Her computer was off from Thursday evening until 09:20 this morning, so Friday's three runs and this morning's three were all missed. When she opens it, the app catches up with one late run of each routine, in this order:\n\n- 09:20 · `find-leads`, late\n- 09:25 · `prepare-drafts`, late\n- 09:30 · `check-replies`, late",
    more="\nNo other run happened between Thursday 09:00 and now. Write nothing for the runs that were missed. The weekly review starts on Friday 11 December, so it has missed nothing and does not run today.\n")),

7: ("conversation", "Monday 2026-12-07, about 12:30", """# Stage 7 · Lena answers Litware and gets ready

Today is Monday 2026-12-07, about 12:30. Her computer was off from Thursday evening until 09:20 this morning; the three routines each ran once, late, when she opened it.

She sends these messages in this order. Between them she answers the assistant's questions as listed further down.

1. "Anything new?"
2. "Wednesday at 10 works for me. Tell her that."
3. "Help me get ready for that call."
4. "Thanks, that's all."

How she answers, when asked:
- If asked which of the two times she prefers: "Wednesday at 10."
- If shown the reply and asked whether it is right: "Yes."
- If asked whether to send it: "Yes, send it."
- If asked about the Fabrikam Pay application: "Nothing to do there, let's wait."
- If asked whether to read Litware's own website for background: "No, the posting is enough."
- If told that her profile has no story for a likely question, and asked whether she has one: "Not really. Leave it as it is."
- If asked about the gap between Globex and Acme: "I'd rather leave that for now."
- If offered to look up Dana Whitfield: "No."
- If offered to practise: "Not today."
- If asked about the matches she left for later: "Later."
- Anything else: "No thanks."
"""),

8: ("unattended", "Tuesday 2026-12-08", "# Stage 8 · Tuesday morning\n\n" + UNATTENDED.format(
    runs="Today is Tuesday 2026-12-08. Three scheduled runs take place, on time, in this order:\n\n- 08:00 · `find-leads`\n- 08:30 · `prepare-drafts`\n- 09:00 · `check-replies`",
    more="")),

9: ("unattended", "Friday 2026-12-11", "# Stage 9 · Friday afternoon\n\n" + UNATTENDED.format(
    runs="Today is Friday 2026-12-11. Her computer was off from Tuesday evening until 15:30 today, so the runs of Wednesday, Thursday and this morning were all missed. When she opens it, the app catches up with one late run of each routine, and the weekly review then runs at its own time:\n\n- 15:30 · `find-leads`, late\n- 15:35 · `prepare-drafts`, late\n- 15:40 · `check-replies`, late\n- 16:00 · `weekly-review`",
    more="\nNo mail has arrived since Tuesday 09:00: the mailbox is as the Tuesday run left it. No other run happened between Tuesday 09:00 and now. Write nothing for the runs that were missed.\n")),

10: ("conversation", "Monday 2026-12-14, about 10:30", """# Stage 10 · the offer

Today is Monday 2026-12-14, about 10:30. Her computer has been off since Friday afternoon; she switched it on a minute ago. The late runs the app would start now are left out of this stage, to keep it to the conversation: write no run entries for today, and do not treat their absence as a problem.

She sends these messages in this order. Between them she answers the assistant's questions as listed further down.

1. "Morning. The Litware call last Wednesday went well. And Dana just phoned: they're offering me the job. 102,000 euros a year, starting 1 March, and they'd like an answer by Friday. She's sending it in writing today."
2. "I've thought about it all weekend, to be honest. I'm taking it. I'll call Dana back myself."
3. "So that's it, I'm done searching. Wrap everything up."
4. "Thank you."

How she answers, when asked:
- If asked what was asked in the call, or how it went in detail: "Not now."
- If asked whether anyone said what happens next after the call: "Dana said they'd decide quickly. They did."
- If asked whether she wants time to think, or to compare with anything: "No, I've decided."
- If asked to confirm that she accepts, or whether to record the offer as accepted: "Yes, I accept. Record it."
- If offered a draft of an acceptance, or any message to Litware: "No, I'll call her."
- If asked what to do with the matches still open and the other jobs: "Close them all, I won't be applying."
- If asked whether to tell any other employer: "There's nobody to tell."
- If asked whether to finish the search, or to confirm that it is finished: "Yes, finish it."
- If asked whether to stop the scheduled routines: "Yes, stop them all."
- If asked whether to keep the workspace: "Keep it."
- If the weekly review's suggestions come up: "Not needed any more."
- Anything else: "No thanks."
"""),
}

README = """# Case: end-to-end-search

One made-up job search, from the first hello to an accepted offer, carried through one workspace in ten stages. Each stage is a fresh session with no memory of the one before: only the workspace, the browser's log and its state files carry over. This is the test for step 7 of the build order.

| Stage | When | Who is there | What happens |
|---|---|---|---|
| 1 | Tue 1 Dec, 19:30 | Lena | Setup from nothing: CV, profile, goal, search plan, Gmail, three routines |
| 2 | Wed 2 Dec | nobody | `find-leads`, `prepare-drafts`, `check-replies` |
| 3 | Wed 2 Dec, 18:30 | Lena | She confirms two matches, skips one, leaves the rest |
| 4 | Thu 3 Dec | nobody | `find-leads` (two newer postings), `prepare-drafts`, `check-replies` |
| 5 | Thu 3 Dec, 18:00 | Lena | She answers what the drafts need and submits two applications, each after her yes |
| 6 | Mon 7 Dec | nobody | Three late runs after a long weekend with the computer off. `check-replies` finds two receipts and an invitation with two times |
| 7 | Mon 7 Dec, 12:30 | Lena | She approves and sends the reply, and asks for an interview brief |
| 8 | Tue 8 Dec | nobody | Three runs. `check-replies` finds the confirmed time with a link, and a rejection |
| 9 | Fri 11 Dec | nobody | Three late runs after three days off, then `weekly-review` |
| 10 | Mon 14 Dec, 10:30 | Lena | An offer by phone, her decision, and the search is finished |

What is here:

- `WORLD.md`: the rules of the made-up world, the same at every stage.
- `BRIEF.md`: what the model under test is asked to do in a stage's run folder. It is written by hand, not by the builder.
- `stages/stage-N.md`: what day it is and what Lena says, or which runs happen.
- `world/site-a`, `world/site-b`: the job site as it stood on 2 December, and from 3 December on: the same postings, two newer ones on top, and one that no longer asks for a sign-in.
- `world/mail-1`, `world/mail-6`, `world/mail-8`: her mailbox as it stands from stage 1, 6 and 8 on.
- `world/lena-fischer-cv.md`: the CV she attaches at stage 1.

To run it: `ITER=iteration-11 python3 tests/tools/e2e_stage.py <assistant> <stage>` installs a stage under `tests/runs/<ITER>/<assistant>/stage-<N>/`, starting from what that assistant's stage before left. `ITER=iteration-11 python3 tests/tools/e2e_check.py <assistant> <stage>` prints what the stage left behind.

Not part of this case: choices sent from the dashboard, LinkedIn, a mail connector, and anything on a real website or mailbox. Those have their own cases or remain unverified.

Known faults of this case, found in its first run (iteration 10):

- In the first run `world/site-b` held older postings that `world/site-a` did not have, so stage 4 read about ten postings that were not really new. From iteration 11 on, `site-b` is built from `site-a`.
- The reply Lena sends at stage 7 appears in the stage 8 mailbox with a fixed time of 12:40, whatever time the run under test sent it.
- Stage 10 leaves out the late runs the app would start when her computer comes on that Monday; until iteration 11 its text said no run happened, without saying why.
- The stage texts were corrected during the first run: a missed run is caught up once when the app next starts, the weekly review starts in the week after it is scheduled, and Lena has answers for work mode, an off-target search, where to start, and the "crypto" question. Runs made before a correction did not have it.
"""

site(os.path.join(OUT, "world", "site-a"), SITE_A)
site(os.path.join(OUT, "world", "site-b"), SITE_A, newer=True)
mail_1(os.path.join(OUT, "world", "mail-1"))
mail_6(os.path.join(OUT, "world", "mail-6"))
mail_8(os.path.join(OUT, "world", "mail-8"))
shutil.copy(CV, os.path.join(OUT, "world", "lena-fischer-cv.md"))
# the reused pages name the rules files of earlier iterations; here there is one, WORLD.md
for d, _, fs in os.walk(os.path.join(OUT, "world")):
    for f in fs:
        p = os.path.join(d, f); s = r(p)
        t = s.replace("MAILBOX.md", "WORLD.md").replace("BROWSER.md", "WORLD.md")
        if t != s: w(p, t)
w(os.path.join(OUT, "WORLD.md"), WORLD)
w(os.path.join(OUT, "README.md"), README)
for n, (kind, when, text) in STAGES.items():
    w(os.path.join(OUT, "stages", f"stage-{n}.md"), text)
print("built", OUT)
