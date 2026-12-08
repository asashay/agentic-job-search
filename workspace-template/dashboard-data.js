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
                level      for a match: "strong" or "possible". The page lists
                           strong matches first, under their own heading
                suggested  the action the page may mark as a suggestion, or null.
                           match: prepare / later / skip
                           application: approve / change / abandon
                           reply: approve / edit / discard
                options    optional, for "input", "question", "problem" and "offer"
                           items: up to three [word, label] pairs, the answers
                           this one item can take, such as ["accept", "Yes, that
                           pay is fine"]. The page shows them as buttons beside
                           "Discuss in chat"; the word is what comes back
                details    [label, text] pairs shown when the row is opened
                links      [label, address] pairs: files in this folder, or web links.
                           For an item about a job the first is always
                           ["Original posting", the posting's own web address]
                waiting    optional. Text shown instead of the buttons when the
                           person has already decided and the assistant has not
                           finished acting, for example an approved application
                           waiting to be submitted
    drafting  applications the assistant is still drafting: company and title.
              They need nothing from the person yet. The page shows each as a
              row marked "Preparing…"
    sendLink  the link the page opens after Send. It starts a new session in
              the assistant's desktop app with the request to carry out the
              choices. WORKSPACE.md gives its form for each assistant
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
    searches  what each source and each search has found, for the section
              "Where the matches come from". One entry per source in the search
              plan: name, read (postings read for the first time, in total),
              week (those in the last 7 days), shortlisted, strong (how many of
              the shortlisted are strong matches), and searches: the same
              figures for each search on that source, named as in the search
              column of seen.csv. A source read by a "look for" line has no
              searches
    runs      one line per routine saying when it last ran and what it did
*/
window.DASHBOARD_DATA = {
  "updated": "2026-12-01T13:02:00",
  "sample": true,
  "needsYou": [
    {
      "kind": "match", "item": "i-0412", "version": 1, "job": "acme-senior-pm-payments",
      "company": "Acme", "title": "Senior PM, payments",
      "level": "strong", "summary": "Strong match · no gaps", "suggested": "prepare",
      "details": [
        ["Why it matches", "Senior title, B2B payments, pay above your floor."],
        ["Gaps", "None."],
        ["Place", "Berlin, hybrid 2 days"],
        ["Pay", "€98–110k, stated"],
        ["Posted", "2 days ago"],
        ["Found on", "LinkedIn jobs"],
        ["Apply", "On the employer's own page"]
      ],
      "links": [["Original posting", "https://example.com/jobs/acme-senior-pm-payments"], ["Saved posting", "jobs/acme-senior-pm-payments/posting.md"]]
    },
    {
      "kind": "input", "item": "i-0431", "version": 1, "job": "contoso-senior-pm-platform",
      "company": "Contoso", "title": "Senior PM, platform",
      "summary": "The form asks something your profile does not answer", "suggested": null,
      "options": [["yes", "Yes, up to 25%"], ["no", "No travel"]],
      "details": [
        ["The question", "Are you willing to travel up to 25% of the time?"],
        ["Why it is asked of you", "Your profile says nothing about travel, and the assistant does not guess."],
        ["What happens next", "Answer in the chat, and the application is finished. You are asked once whether to keep the answer for other forms."]
      ],
      "links": [["Original posting", "https://example.com/jobs/contoso-senior-pm-platform"]]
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
        ["Original posting", "https://example.com/jobs/northwind-group-pm"],
        ["Resume", "jobs/northwind-group-pm/resume.md"],
        ["Cover letter", "jobs/northwind-group-pm/cover-letter.md"],
        ["All answers", "jobs/northwind-group-pm/answers.md"]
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
    },
    {
      "kind": "question", "item": "i-0440", "version": 1, "job": "fabrikam-senior-pm",
      "company": "Fabrikam", "title": "Possible rejection, date unclear",
      "summary": "A message says they will not move forward, but it is dated before you applied.", "suggested": null,
      "options": [["rejected", "Yes, mark it rejected"], ["keep", "No, keep it open"]],
      "details": [
        ["What was found", "A message from Fabrikam dated 25 Nov. Your tracker shows this application as sent on 1 Dec."],
        ["What happens next", "Your choice is recorded in the tracker. Nothing is sent to the company."]
      ],
      "links": [["Original posting", "https://example.com/jobs/fabrikam-senior-pm"]]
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
    }
  ],
  "sendLink": "",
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
  "searches": [
    { "name": "linkedin-jobs", "read": 188, "week": 44, "shortlisted": 31, "strong": 9, "searches": [
      { "name": "\"senior product manager\"", "read": 121, "week": 28, "shortlisted": 26, "strong": 8 },
      { "name": "\"group product manager\"",  "read": 67,  "week": 16, "shortlisted": 5,  "strong": 1 }
    ] },
    { "name": "stepstone", "read": 141, "week": 33, "shortlisted": 19, "strong": 5, "searches": [
      { "name": "\"senior product manager\"", "read": 96, "week": 22, "shortlisted": 17, "strong": 5 },
      { "name": "\"group product manager\"",  "read": 45, "week": 11, "shortlisted": 2,  "strong": 0 }
    ] },
    { "name": "web-search", "read": 62, "week": 14, "shortlisted": 4, "strong": 1, "searches": [
      { "name": "\"senior product manager\"", "read": 40, "week": 9, "shortlisted": 4, "strong": 1 },
      { "name": "\"group product manager\"",  "read": 22, "week": 5, "shortlisted": 0, "strong": 0 }
    ] },
    { "name": "acme-careers", "read": 21, "week": 5, "shortlisted": 4, "strong": 2, "searches": [] }
  ],
  "runs": [
    "Leads checked 2026-12-01 08:04 · 24 new, 7 shortlisted",
    "Replies checked 2026-12-01 13:02 · 1 invitation, 2 rejections"
  ]
};
