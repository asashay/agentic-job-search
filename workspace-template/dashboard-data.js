/*
  DASHBOARD DATA. Written by the assistant at the end of every run.
  Do not edit by hand: it is replaced on the next run.

  The copy that ships with the template holds made-up sample data ("sample": true)
  so the page has something to show before the first run.

  Shape
    updated   when this file was written, as an ISO date and time
    sample    true only for the made-up data in the template
    needsYou  everything waiting for the person, one entry per item:
                kind       "match", "input", "application", "reply", "offer",
                           "question" or "problem". "input" is a question the
                           assistant cannot answer from the profile. "question"
                           is anything else it needs to ask; "problem" is a
                           source or channel it could not read. Those three and
                           offers are answered in the chat
                item       the inbox item's id
                version    which version of its content this is; a decision
                           counts only for the version it was made on
                job        the job's id in the tracker
                company, title, summary   what the row shows
                suggested  the action the page may mark as a suggestion, or null.
                           match: prepare / later / skip
                           application: approve / change / abandon
                           reply: approve / edit / discard
                details    [label, text] pairs shown when the row is opened
                links      [label, address] pairs: files in this folder, or web links
                waiting    optional. Text shown instead of the buttons when the
                           person has already decided and the assistant has not
                           finished acting, for example an approved application
                           waiting to be submitted
    drafting  applications the assistant is still drafting: company and title.
              They need nothing from the person yet
    interviews  upcoming and recent interviews, one entry per round. Everything
              here is taken from the employer's emails (or from what the person
              told the assistant); a detail the email does not give is left out,
              never guessed.
                item       the job's id and the round's id, joined with a slash,
                           because round ids repeat from job to job
                version    the round's version
                job, company, title   as above
                summary    the round, the time and the format, in one line
                suggested  "prepare" when a brief would be timely, or null
                brief      null when there is no brief yet. Otherwise
                           { status: "preparing" } or
                           { status: "ready", link: the brief's file }
                details    [label, text] pairs: when, format, who with, where,
                           what they asked the person to prepare, and which
                           email it came from
                links      as above
    funnel    read: postings read, in total and in the last 7 days
              stages: each stage with how many jobs ever reached it, in total
              and in the last 7 days
    board     the groups under "In progress now", each shown as a number that
              opens into a list: name, count, and cards (company, title, status).
              Only stages where the person is waiting on the employer belong
              here: applied and interviewing. Preparing is not a group, because
              everything in it that needs the person is under needsYou
    runs      one line per routine saying when it last ran and what it did
*/
window.DASHBOARD_DATA = {
  "updated": "2026-12-01T13:02:00",
  "sample": true,
  "needsYou": [
    {
      "kind": "match", "item": "i-0412", "version": 1, "job": "acme-senior-pm-payments",
      "company": "Acme", "title": "Senior PM, payments",
      "summary": "Strong match · no gaps", "suggested": "prepare",
      "details": [
        ["Why it matches", "Senior title, B2B payments, pay above your floor."],
        ["Gaps", "None."],
        ["Place", "Berlin, hybrid 2 days"],
        ["Pay", "€98–110k, stated"],
        ["Posted", "2 days ago"],
        ["Found on", "LinkedIn jobs"],
        ["Apply", "On the employer's own page"]
      ],
      "links": [["Saved posting", "jobs/acme-senior-pm-payments/posting.md"]]
    },
    {
      "kind": "match", "item": "i-0413", "version": 1, "job": "globex-product-lead",
      "company": "Globex", "title": "Product lead",
      "summary": "Possible match · pay 8% under your floor", "suggested": null,
      "details": [
        ["Why it matches", "Product lead at a B2B software company, remote in the EU."],
        ["Gaps", "Pay €87k is 8% under your floor. Equity is offered, which is on your \"still possible\" list."],
        ["Posted", "5 days ago"],
        ["Found on", "StepStone"],
        ["Apply", "On the job site"]
      ],
      "links": [["Saved posting", "jobs/globex-product-lead/posting.md"]]
    },
    {
      "kind": "match", "item": "i-0414", "version": 1, "job": "initech-head-of-product",
      "company": "Initech", "title": "Head of product",
      "summary": "A stretch · director-level title", "suggested": null,
      "details": [
        ["Why it matches", "Fintech, Berlin, pay above your floor."],
        ["Gaps", "Director-level title, and asks for 3 years of people management. Both are on your \"a stretch\" list."],
        ["Posted", "1 day ago"],
        ["Found on", "Initech careers page"]
      ],
      "links": [["Saved posting", "jobs/initech-head-of-product/posting.md"]]
    },
    {
      "kind": "input", "item": "i-0431", "version": 1, "job": "contoso-senior-pm-platform",
      "company": "Contoso", "title": "Senior PM, platform",
      "summary": "The form asks something your profile does not answer", "suggested": null,
      "details": [
        ["The question", "Are you willing to travel up to 25% of the time?"],
        ["Why it is asked of you", "Your profile says nothing about travel, and the assistant does not guess."],
        ["What happens next", "Answer in the chat, and the application is finished. You are asked once whether to keep the answer for other forms."]
      ],
      "links": []
    },
    {
      "kind": "application", "item": "i-0398", "version": 3, "job": "northwind-group-pm",
      "company": "Northwind", "title": "Group PM",
      "summary": "Resume, cover letter, 6 answers · version 3", "suggested": "approve",
      "details": [
        ["Resume", "Tailored: payments projects moved first, 2 bullets reworded. Nothing added."],
        ["Cover letter", "Northwind's move into B2B payments is the kind of problem I have spent four years on…"],
        ["Notice period", "2 months"],
        ["Salary expectation", "€100k"],
        ["Work authorisation", "EU citizen"],
        ["Check this", "Years of people management: answered \"2\". Your profile is not explicit."]
      ],
      "links": [
        ["Resume", "jobs/northwind-group-pm/resume.md"],
        ["Cover letter", "jobs/northwind-group-pm/cover-letter.md"],
        ["All answers", "jobs/northwind-group-pm/answers.md"]
      ]
    },
    {
      "kind": "application", "item": "i-0401", "version": 1, "job": "adatum-senior-pm-data",
      "company": "Adatum", "title": "Senior PM, data",
      "summary": "Resume, 4 answers · version 1", "suggested": "approve",
      "details": [
        ["Resume", "Tailored: data platform work moved first. Nothing added."],
        ["Cover letter", "Not asked for."],
        ["Notice period", "2 months"],
        ["Salary expectation", "€98k"],
        ["Work authorisation", "EU citizen"]
      ],
      "links": [
        ["Resume", "jobs/adatum-senior-pm-data/resume.md"],
        ["All answers", "jobs/adatum-senior-pm-data/answers.md"]
      ]
    },
    {
      "kind": "reply", "item": "i-0420", "version": 2, "job": "wingtip-group-pm",
      "company": "Wingtip", "title": "Group PM",
      "summary": "Draft: \"Thursday at 10:00 works for me…\" · version 2", "suggested": "approve",
      "details": [
        ["Their message", "Tue 14:10\nCould you do a second interview on Thursday at 10:00 or Friday at 14:00?"],
        ["Draft reply", "Thursday at 10:00 works for me. Could you let me know who I will be speaking with? Thank you."],
        ["Goes out on", "Email, in the same thread"]
      ],
      "links": []
    }
  ],
  "interviews": [
    {
      "kind": "interview", "item": "litware-senior-pm-growth/v-0002", "version": 1, "job": "litware-senior-pm-growth",
      "company": "Litware", "title": "Senior PM, growth",
      "summary": "Round 2 · Thu 3 Dec, 10:00 · video call, 45 minutes", "suggested": "prepare",
      "brief": null,
      "details": [
        ["When", "Thursday 3 December, 10:00 to 10:45, Berlin time"],
        ["Format", "Video call"],
        ["With", "Dana Okafor, Head of Product, and Sam Reyes, Engineering Manager"],
        ["Where", "Video link in the calendar invitation"],
        ["They asked you to", "Be ready to walk through one product you took from idea to launch."],
        ["Taken from", "Email from recruiting at Litware, Tue 1 Dec 09:12, and its calendar invitation"]
      ],
      "links": []
    },
    {
      "kind": "interview", "item": "wingtip-group-pm/v-0001", "version": 1, "job": "wingtip-group-pm",
      "company": "Wingtip", "title": "Group PM",
      "summary": "Round 2 · not fixed yet · they offered Thu 10:00 or Fri 14:00", "suggested": null,
      "brief": null,
      "details": [
        ["When", "Not fixed. They offered Thursday 3 December at 10:00 or Friday 4 December at 14:00."],
        ["Format", "Not stated"],
        ["With", "Not stated"],
        ["Next step", "Your reply accepting Thursday is drafted and waiting under \"Needs you\"."],
        ["Taken from", "Email from the hiring manager at Wingtip, Tue 1 Dec 14:10"]
      ],
      "links": []
    },
    {
      "kind": "interview", "item": "fourth-coffee-product-lead/v-0001", "version": 2, "job": "fourth-coffee-product-lead",
      "company": "Fourth Coffee", "title": "Product lead",
      "summary": "Round 1 · held Mon 30 Nov · awaiting their answer", "suggested": null,
      "brief": { "status": "ready", "link": "jobs/fourth-coffee-product-lead/interview-prep.md" },
      "details": [
        ["When", "Monday 30 November, 15:00 to 15:30. Held."],
        ["Format", "Phone call"],
        ["With", "Priya Nair, Talent Partner"],
        ["They said", "They will come back with next steps by the end of the week."],
        ["Taken from", "Email from Fourth Coffee, Thu 26 Nov 11:40"]
      ],
      "links": [["Interview brief", "jobs/fourth-coffee-product-lead/interview-prep.md"]]
    }
  ],
  "drafting": [
    { "company": "Trey Research", "title": "Senior PM" }
  ],
  "funnel": {
    "read": { "total": 412, "week": 96 },
    "stages": [
      { "name": "Shortlisted",  "total": 58, "week": 12 },
      { "name": "Confirmed",    "total": 21, "week": 5 },
      { "name": "Applied",      "total": 14, "week": 4 },
      { "name": "Interviewing", "total": 4,  "week": 2 },
      { "name": "Offer",        "total": 1,  "week": 1 }
    ]
  },
  "board": [
    { "name": "Applied", "count": 9, "cards": [
      { "company": "Tailspin Toys",    "title": "Product lead",      "status": "Waiting 6 days · check 12 Dec" },
      { "company": "Fabrikam",         "title": "Senior PM",         "status": "Waiting 2 days" },
      { "company": "Proseware",        "title": "Senior PM, B2B",    "status": "Waiting 9 days · nobody has written yet · closes as no response 22 Dec" },
      { "company": "Woodgrove",        "title": "Product lead",      "status": "Waiting 4 days" },
      { "company": "Lucerne",          "title": "Group PM",          "status": "Waiting 3 days" },
      { "company": "Margie's Travel",  "title": "Senior PM",         "status": "Waiting 3 days" },
      { "company": "Alpine Ski House", "title": "Product lead",      "status": "Waiting 1 day" },
      { "company": "Blue Yonder",      "title": "Senior PM, growth", "status": "Waiting 1 day" },
      { "company": "Coho",             "title": "Senior PM",         "status": "Applied today" }
    ] },
    { "name": "Interviewing", "count": 3, "cards": [
      { "company": "Litware",       "title": "Senior PM, growth", "status": "Round 2 · Thu 10:00" },
      { "company": "Wingtip",       "title": "Group PM",          "status": "Reply drafted · decide above" },
      { "company": "Fourth Coffee", "title": "Product lead",      "status": "Round 1 held · awaiting result" }
    ] }
  ],
  "runs": [
    "Leads checked 2026-12-01 08:04 · 24 new, 7 shortlisted",
    "Replies checked 2026-12-01 13:02 · 1 invitation, 2 rejections"
  ]
};
