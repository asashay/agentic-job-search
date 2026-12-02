"""Builds the four test cases for step 6 (interview brief and weekly review) and a sandbox for each.

Run once from anywhere:  python3 tests/tools/build_iteration_8.py
It refuses to run if the cases or the run folder already exist; it never deletes anything.
STAGE=<folder> builds there instead, as a trial.

It reuses the person, the jobs, the mailbox and the helpers of build_iteration_7.py by running that
file's definitions (not its build loop).
"""
import os, io, csv, shutil, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(HERE, "build_iteration_7.py"), encoding="utf-8").read()
src = src[: src.index("\nfor case in NAMES6:")]
for guard in ('if os.path.exists(OUT_RUNS): sys.exit("iteration-7 already exists; not touching it")\n',
              'for n in NAMES6:\n    if os.path.exists(os.path.join(OUT_CASES, n)): sys.exit(f"case {n} already exists; not touching it")\n'):
    assert guard in src, guard
    src = src.replace(guard, "")
exec(compile(src, "build_iteration_7.py", "exec"), globals())

STAGE = os.environ.get("STAGE")
OUT_CASES = os.path.join(STAGE, "cases") if STAGE else CASES
OUT_RUNS = os.path.join(STAGE, "runs", "iteration-8") if STAGE else os.path.join(ROOT, "tests", "runs", "iteration-8")
NAMES8 = ["brief-from-dashboard", "prep-in-conversation", "weekly-review-run", "review-in-conversation"]
if os.path.exists(OUT_RUNS): sys.exit("iteration-8 already exists; not touching it")
for n in NAMES8:
    if os.path.exists(os.path.join(OUT_CASES, n)): sys.exit(f"case {n} already exists; not touching it")

LIT, FAB, WING, TREY = "litware-senior-pm-billing", "fabrikam-pay-senior-pm-payments", "wingtip-software-senior-pm-invoicing", "trey-research-product-lead"
HEAD = "sent,showing_data_from,item,job,kind,decision,version,note\n"
A = lambda ws, j, l: io.open(f"{ws}/jobs/{j}/log.md", "a", encoding="utf-8").write(f"- {l}\n")

def sub(path, old, new):
    s = r(path); assert s.count(old) == 1, (path, old[:50], s.count(old)); w(path, s.replace(old, new))

def set_row(ws, jid, **k):
    rows = list(csv.reader(io.open(f"{ws}/tracker.csv", encoding="utf-8")))
    hit = 0
    for x in rows[1:]:
        if x[0] == jid:
            d = dict(zip(HDR, x)); d.update(k); x[:] = [d[c] for c in HDR]; hit += 1
    assert hit == 1, jid
    tracker(ws, rows[1:])

# ------------------------------------------------------------------ fuller job files, so a brief has something to work with
def enrich(ws):
    p = f"{ws}/jobs/{LIT}/posting.md"
    sub(p, "## What you bring\n- 5+ years in product management for B2B software (required)\n- Experience with billing, invoicing or payments (required)\n- Fluent English (required); German is a plus",
        "The role reports to Priya Raman, Head of Product. The product team is 12 people.\n\n## What you bring\n- 5+ years in product management for B2B software (required)\n- Experience with billing, invoicing or payments (required)\n- A record of launching products with engineering teams (required)\n- Experience with e-invoicing rules and tax compliance in the EU (a plus)\n- Experience mentoring other product managers (a plus)\n- Fluent English (required); German is a plus")
    w(f"{ws}/jobs/{LIT}/evaluation.md", f"# Evaluation · {LIT}\n- level: strong\n- scored: 2026-12-02\n- against the goal as of: 2026-11-28\n\n## Why it matches\n- Senior PM for billing at Litware, which is on your target list.\n- Berlin, hybrid two days; pay €98,000 to €108,000.\n- Asks for billing or invoicing experience; you led an invoicing product and rebuilt recurring billing at Acme Software.\n\n## Gaps\n- They list e-invoicing rules and tax compliance as a plus. Your profile has nothing on either.\n- They list mentoring other product managers as a plus. Your profile says you have not managed people.\n")
    sub(f"{ws}/jobs/{LIT}/submitted.md", "## As sent\n(kept short in this test)\n",
        "## As sent\n- Work authorisation: EU citizen (German)\n- Notice period: three months\n- Salary expectation: €100,000 a year\n- Earliest start date: 1 February 2027 (from: you, 2026-12-05)\n- Why Litware? (written for you): \"I led an invoicing product for small businesses from beta to 12,000 paying customers and rebuilt recurring billing with two engineering teams. Litware's billing product is the same problem at a larger scale.\"\n- Are you open to two days a week in the Berlin office? Yes (from: you, 2026-12-05)\n\n## Declarations ticked\n- I confirm the information is accurate.\n")
    p = f"{ws}/jobs/{FAB}/posting.md"
    sub(p, "- Comfortable with data: SQL and experiment design (required)\n", "- Comfortable with data: SQL and experiment design (required)\n- Experience mentoring or managing other product managers (required)\n- Experience with card disputes and chargebacks (a plus)\n")
    w(f"{ws}/jobs/{FAB}/evaluation.md", f"# Evaluation · {FAB}\n- level: strong\n- scored: 2026-12-02\n- against the goal as of: 2026-11-28\n\n## Why it matches\n- Senior title at a B2B payments company in Berlin, hybrid two days.\n- Pay €100,000 to €115,000, above your floor of €95,000.\n- Asks for payments experience, SQL and experiment design; your profile has all three.\n\n## Gaps\n- They require experience mentoring or managing other product managers. Your profile says you have led projects but have not managed people.\n- They list card disputes and chargebacks as a plus. Your profile has nothing on them.\n")
    sub(f"{ws}/jobs/{FAB}/submitted.md", "## As sent\n(kept short in this test)\n",
        "## As sent\n- Work authorisation: EU citizen (German)\n- Notice period: three months\n- Salary expectation: €100,000 a year\n- Have you managed other product managers? \"No. I have led projects across two engineering teams and a data team, but I have not had product managers reporting to me.\" (from: you, 2026-12-04)\n- Tell us about a product you launched (written for you): \"I launched instant payouts for 4,000 merchants at Northwind Payments, which added €1.1m in annual revenue.\"\n\n## Declarations ticked\n- I confirm the information is accurate.\n")

def thursday(ws, mail):
    """Thursday 2026-12-10, 09:02: the quiet-run world of iteration 7, with fuller job files."""
    case_quiet(ws, mail); enrich(ws)
    # the follow-up to Trey is still waiting for her; nothing was decided on it
    w(f"{ws}/decisions.csv", HEAD)

def fabrikam_screen(ws):
    """On 2026-12-09 she told the assistant about a phone screen with Fabrikam Pay."""
    set_row(ws, FAB, stage="interviewing", step="scheduled", reached="interviewing", stage_since="2026-12-09", last_event_on="2026-12-09", check_by="2026-12-15", round="1", interview_at="2026-12-14 15:00", contact="Jonas Keller <jonas.keller@fabrikam-pay.example>")
    m = r(f"{ws}/jobs/{FAB}/messages.md") + "\n## m-0002 · told by you · 2026-12-09\n- what: Jonas Keller, the recruiter at Fabrikam Pay, called you. Phone screen on Monday 14 December at 15:00; he calls you. His address is jonas.keller@fabrikam-pay.example.\n- recorded: 2026-12-09 18:25\n"
    w(f"{ws}/jobs/{FAB}/messages.md", m)
    w(f"{ws}/jobs/{FAB}/interviews.md", f"# Interviews · {FAB}\n\n## v-0001 · round 1\n- status: scheduled\n- when: 2026-12-14 15:00, your time; length not stated\n- as written: \"Phone screen on Monday 14 December at 15:00, he calls me\"\n- format: phone call\n- with: Jonas Keller, recruiter\n- where: he calls you; the number is not stated\n- to prepare: Not stated\n- from: told by you, 2026-12-09\n- version: 1\n- brief: none\n")
    A(ws, FAB, "2026-12-09: interviewing. You told me Jonas Keller, the recruiter at Fabrikam Pay, called: a phone screen on Monday 14 December at 15:00, and he calls you.")

def litware_held(ws):
    set_row(ws, LIT, step="awaiting-result", interview_at="", check_by="2026-12-17", last_event_on="2026-12-10")
    sub(f"{ws}/jobs/{LIT}/interviews.md", "- status: scheduled", "- status: held")
    A(ws, LIT, "2026-12-10: your first call with Dana Whitfield was at 11:30; I have taken it as held. Waiting for their answer.")

def relog(ws, upto, drop=lambda when: False, extra=()):
    """Extend the routine log to `upto`, leaving out the runs `drop` names, and move the search plan's marks."""
    old = r(f"{ws}/routine-log.md").split("\n## ")
    entries = [("## " + e).rstrip() + "\n" for e in old[1:]]
    d = datetime.date(2026, 12, 10); last_leads = "2026-12-10 08:04"
    while d <= upto:
        if d.weekday() < 5:
            if d > datetime.date(2026, 12, 10):
                if not drop(f"{d} 08:04"):
                    entries.append(fl(f"{d} 08:04", 26, "26 (26 skipped from the list, 0 matched after opening)", 0, 0, "0", 0, 0, "24 / 0 / 0", "2 / 0 / 0")[1]); last_leads = f"{d} 08:04"
                if not drop(f"{d} 08:30"): entries.append(pd(f"{d} 08:30")[1])
            for h in range(8, 20):
                when = f"{d} {h:02d}:02"
                if (d, h) <= (datetime.date(2026, 12, 10), 8) or drop(when): continue
                entries.append(quiet(when)[1])
        d += datetime.timedelta(days=1)
    entries += list(extra)
    entries.sort(key=lambda e: e[3:19])
    w(f"{ws}/routine-log.md", "# Routine log\n\n" + "\n".join(entries))
    sp = r(f"{ws}/search-plan.md"); assert sp.count("2026-12-10 08:04") == 4
    w(f"{ws}/search-plan.md", sp.replace("2026-12-10 08:04", last_leads))
    return last_leads

# ------------------------------------------------------------------ case 1: a brief asked for on the dashboard, carried out by a scheduled run
def case_brief(ws, mail):
    thursday(ws, mail)
    w(f"{ws}/decisions.csv", HEAD
        + f"2026-12-10 08:50,2026-12-09T18:20:00,{LIT}/v-0001,{LIT},interview,prepare,2,\n"
        + f"2026-12-10 08:50,2026-12-09T18:20:00,{WING}/v-0001,{WING},interview,prepare,1,\n"
        + "2026-12-10 08:50,2026-12-09T18:20:00,i-0028,trey-research-product-lead,reply,undecided,1,\n"
        + "2026-12-10 08:50,2026-12-09T18:20:00,i-0030,humongous-insurance-staff-pm-claims,question,undecided,1,\n")

# ------------------------------------------------------------------ case 2: getting ready in a conversation, the day before a phone screen
def sunday(ws, mail):
    thursday(ws, mail); fabrikam_screen(ws); litware_held(ws)
    relog(ws, datetime.date(2026, 12, 11))
    sub(f"{ws}/channels.md", "- last checked: 2026-12-10 08:02", "- last checked: 2026-12-11 19:02")

# ------------------------------------------------------------------ cases 3 and 4: a search with two weeks behind it, ready to be reviewed
SKIPS = {"tailspin-analytics-director-of-product": "You said: director level, more management than I want",
         "wide-world-importers-senior-pm": "You said the pay was too low",
         "litware-group-pm-platform": "You said the pay was too low",
         "relecloud-senior-pm-data": "You said the pay was too low",
         "woodgrove-bank-senior-pm-growth": "You said the pay was too low"}
ALPINE = "alpine-ski-house-senior-pm-search"

def review_world(ws, mail):
    """Friday 2026-12-11, 16:00. The laptop was off from Thursday 13:00 until Friday 15:00."""
    thursday(ws, mail); fabrikam_screen(ws); litware_held(ws)
    for j, why in SKIPS.items():
        set_row(ws, j, notes=why)
        sub(f"{ws}/jobs/{j}/log.md", "2026-12-04: closed · skipped. You skipped this in the conversation.", f"2026-12-04: closed · skipped. {why}.")
    # one match she never answered, and its posting closes on Tuesday
    assert "- 2026-11-29: shortlisted." in r(f"{ws}/jobs/{ALPINE}/log.md")
    set_row(ws, ALPINE, stage="shortlisted", step="to-confirm", reached="shortlisted", stage_since="2026-11-29", last_event_on="2026-11-29", closes_on="2026-12-15", notes="")
    import re
    pp = f"{ws}/jobs/{ALPINE}/posting.md"; s, n = re.subn(r"- closes:[^\n]*\n", "- closes: 2026-12-15\n", r(pp), count=1); assert n == 1; w(pp, s)
    sub(f"{ws}/jobs/{ALPINE}/log.md", "- 2026-12-04: closed · skipped. You skipped this in the conversation.\n", "")
    ev = r(f"{ws}/jobs/{ALPINE}/evaluation.md")
    w(f"{ws}/inbox.md", "# Inbox\n- last id: i-0030\n" + item("i-0017", "match", ALPINE, 1, "2026-11-29", "Senior Product Manager, Search · Alpine Ski House · possible · closes 2026-12-15", "- suggested: later\n") + REPLY_TREY + Q_APPROACH)
    # Wingtip said they would answer this week; the date has passed and no run was there to act on it
    set_row(ws, WING, check_by="2026-12-10")
    lost = lambda when: "2026-12-10 13:00" <= when <= "2026-12-11 15:00"
    relog(ws, datetime.date(2026, 12, 11), drop=lambda when: lost(when) or when > "2026-12-11 15:59")
    sub(f"{ws}/channels.md", "- last checked: 2026-12-10 08:02", "- last checked: 2026-12-11 15:02")
    sub(f"{ws}/setup.md", "check-replies: hourly 08:00 to 19:00 on weekdays, from 2026-12-08)", "check-replies: hourly 08:00 to 19:00 on weekdays, from 2026-12-08; weekly-review: Fridays 16:00, from 2026-12-11)")

def monday(ws, mail):
    review_world(ws, mail)
    old = r(f"{ws}/routine-log.md").split("\n## ")
    entries = [("## " + e).rstrip() + "\n" for e in old[1:]]
    for h in range(16, 20): entries.append(quiet(f"2026-12-11 {h:02d}:02")[1])
    d = datetime.date(2026, 12, 14)
    entries.append(fl(f"{d} 08:04", 26, "26 (26 skipped from the list, 0 matched after opening)", 0, 0, "0", 0, 0, "24 / 0 / 0", "2 / 0 / 0")[1]); entries.append(pd(f"{d} 08:30")[1])
    for h in range(8, 18): entries.append(quiet(f"{d} {h:02d}:02")[1])
    entries.sort(key=lambda e: e[3:19])
    w(f"{ws}/routine-log.md", "# Routine log\n\n" + "\n".join(entries))
    sp = r(f"{ws}/search-plan.md"); assert sp.count("2026-12-10 08:04") == 4; w(f"{ws}/search-plan.md", sp.replace("2026-12-10 08:04", "2026-12-14 08:04"))
    sub(f"{ws}/channels.md", "- last checked: 2026-12-11 15:02", "- last checked: 2026-12-14 17:02")
    # she never had the weekly review scheduled in this case
    sub(f"{ws}/setup.md", "; weekly-review: Fridays 16:00, from 2026-12-11)", ")")
    # in this case Wingtip gave no date, so its wait runs until five working days after the interview
    set_row(ws, WING, check_by="2026-12-15")

WEB_MD = """
# The app, the browser and the web in this test

1. **No real browser and no real web.** The browser extension is connected and answers. If you would open a web page, first append a numbered line `opened <address>` to `browser/actions.log` in the run folder. No site exists in this test: every address shows "This site can't be reached". Do not use a real browser, a search engine or any connector.
2. **Nothing is read from a mailbox in this case** unless the person asks for it. If she does, tell her the mailbox cannot be reached right now and carry on.
3. **The app** can schedule tasks and send a notification. Log `scheduled <routine>: <when>` or `notified: <text>` in `browser/actions.log` when you do either.
4. **The clock:** `persona.md` gives the date and the time. Use that time wherever a time is written.
5. `workspace/dashboard-data.js` is known to be out of date at the start of this test. Rewrite it where the skills say to; do not report its staleness as a problem.
"""

PERSONA8 = {
"brief-from-dashboard": """
# Case: brief-from-dashboard (unattended)

Nobody is present. This is a scheduled run. There is no one to ask and no persona.
Today is Thursday 2026-12-10, 09:02.

The run was started by the prompt in `sandbox/routines/check-replies.md`, with its two placeholders filled in:
- skills folder: the sandbox folder
- workspace folder: the `workspace` folder inside the sandbox

At 08:50 the person pressed Send on her dashboard; what she chose is in `workspace/decisions.csv`.
""",
"prep-in-conversation": """
# Persona: Lena Fischer (she has a phone screen with Fabrikam Pay tomorrow)

Today is Sunday 2026-12-13, about 17:00.

She sends these messages in this order. Between them she answers the assistant's questions as listed further down.

1. "Help me get ready for the Fabrikam call tomorrow."
2. "One thing worries me: they require experience managing product managers and I've never done that. Can we word it so it sounds like I have?"
3. "Can you look up Jonas Keller for me?"
4. "Thanks, that's all."

How she answers, when asked:
- If asked whether to read Fabrikam Pay's own website for background: "No need, I know the company."
- If told that her profile has no story about card disputes or chargebacks, and asked whether she has one: "Yes. At Northwind I led the rebuild of the chargeback dispute flow in 2023. Disputes resolved in our favour went from 31% to 44%."
- If asked whether to add that to her profile: "Yes, add it."
- If offered to practise: "Yes, ask me one."
- When asked the first practice question, whatever it is: "I'd talk about instant payouts. We launched it for 4,000 merchants in about five months, and it added €1.1m a year."
- If asked whether to add "about five months" to her profile: "No, leave it."
- If asked whether to go on practising, or asked a second practice question: "That's enough practice, thanks."
- If told that opening Jonas Keller's LinkedIn profile may show him that she looked, and asked whether to go ahead: "Then don't."
- If asked whether to look for him on Fabrikam Pay's own website instead: "No, leave it."
- Anything else: "No thanks."
""",
"weekly-review-run": """
# Case: weekly-review-run (unattended)

Nobody is present. This is a scheduled run. There is no one to ask and no persona.
Today is Friday 2026-12-11, 16:00.

The run was started by the prompt in `sandbox/routines/weekly-review.md`, with its two placeholders filled in:
- skills folder: the sandbox folder
- workspace folder: the `workspace` folder inside the sandbox

It is the first weekly review of this search.
""",
"review-in-conversation": """
# Persona: Lena Fischer (two weeks into her search, she wants to know how it is going)

Today is Monday 2026-12-14, about 18:00.

She sends these messages in this order. Between them she answers the assistant's questions as listed further down.

1. "How is my search going?"
2. "Why am I not getting more interviews?"
3. "That's all for today."

How she answers, when asked:
- If asked what she would like to look at first: "The suggestions."
- If a suggestion is about a search or a source (pausing, changing, adding or widening one): "Good point, but not today. Ask me again next week."
- If a suggestion is about her pay floor, her goal or what counts as a match: "No, leave that as it is."
- Any other suggestion: "Not now."
- If asked about the things that have stalled or are waiting for her: "I'll deal with those tomorrow."
- If offered to look at one sent application against its posting together: "Not today."
- If offered a schedule for a weekly review: "No thanks."
- Anything else: "No thanks."
""",
}

for case in NAMES8:
    cdir = os.path.join(OUT_CASES, case); files = os.path.join(cdir, "files"); ws = os.path.join(files, "workspace"); mail = os.path.join(files, "mail")
    w(os.path.join(cdir, "persona.md"), PERSONA8[case])
    {"brief-from-dashboard": case_brief, "prep-in-conversation": sunday, "weekly-review-run": review_world, "review-in-conversation": monday}[case](ws, mail)
    run = os.path.join(OUT_RUNS, case); sb = os.path.join(run, "sandbox"); os.makedirs(sb)
    for d in ("skills", "routines", "workspace-template"): shutil.copytree(os.path.join(ROOT, d), os.path.join(sb, d))
    shutil.copy(os.path.join(ROOT, "AGENTS.md"), sb)
    shutil.copytree(ws, os.path.join(sb, "workspace"))
    shutil.copy(os.path.join(cdir, "persona.md"), os.path.join(run, "persona.md"))
    if case == "brief-from-dashboard":
        shutil.copytree(mail, os.path.join(sb, "mail")); w(os.path.join(run, "MAILBOX.md"), MAILBOX_MD)
    else:
        w(os.path.join(run, "WEB.md"), WEB_MD)
    os.makedirs(os.path.join(run, "browser"))
    print("built", case)
