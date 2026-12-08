# Agentic Job Search

A framework for any AI assistant to run your job search. It does the legwork: finding leads, shortlisting matches, applying, replying to messages and preparing you for interviews.

It is local first: your profile, tracker and drafts live in a folder on your computer. It needs only the assistant's desktop app and browser extension.

Every part is a plain-text skill, so you can change any of it to fit your search.

## How it works

Every job search goes through the same four stages. The assistant does the work in each one, much of it on a schedule while you are away.

![Agentic job search: the AI assistant finds leads, applies, follows up and briefs you for interviews. You give your profile and goal, pick the matches, approve each application and each reply, and do the interview.](assets/agentic-job-search.svg)

## Before you start

You'll need an AI assistant from any lab, with two things:

- **Its desktop app**, with access to a folder on your computer. The folder holds your profile, tracker and drafts.
- **Its browser extension**, in the browser where you are signed in to your job sites and mail.

## Quick start

1. Download the repository:

   ```bash
   git clone https://github.com/asashay/agentic-job-search.git
   ```

   Or use **Code → Download ZIP** on GitHub.
2. Open the `agentic-job-search` folder in your assistant's desktop app.
3. Run `/setup-job-search` in Claude, `$setup-job-search` in ChatGPT or `/skill:setup-job-search` in Kimi. In any other assistant, say "help me with my job search".

The assistant takes it from there: it checks the desktop app and browser extension, creates the folder for your data, builds your profile and goal with you, and offers to schedule the daily runs.

During setup it asks whether you want to hear about updates to this repository. If you say yes, it checks once a day and suggests updating when there is a newer version, whether you cloned the folder or downloaded the ZIP. Nothing is updated automatically; you decide each time.

## Under the hood

Each stage is run by a few skills. The assistant stops at the end of every stage and waits for you: nothing goes out under your name without your yes, and a scheduled run never submits an application or sends a message.

![Under the hood: the skills behind each stage, and the point in each where you decide.](assets/under-the-hood.svg)

| Stage | Skill | Model | What it does |
|---|---|---|---|
| Setup | [`job-search-guide`](skills/job-search-guide/SKILL.md) | Fast | Entry point for every session. Checks the desktop app and browser extension, runs setup, then tells you what changed and what is waiting. |
| Setup | [`job-profile`](skills/job-profile/SKILL.md) | Strongest | Builds your profile from your LinkedIn, your CV or a conversation, and writes up what you are looking for. |
| Setup | [`job-sources`](skills/job-sources/SKILL.md) | Fast | Turns your goal into a search plan: which job sites, and which searches on each. |
| Setup | [`job-channels`](skills/job-channels/SKILL.md) | Fast | Connects your mail so replies can be read. |
| 1 · Find | [`job-discover`](skills/job-discover/SKILL.md) | Fast | Runs the searches, reads each new posting once, scores it against your goal and shortlists the matches. |
| 1 · Find | [`job-inbox`](skills/job-inbox/SKILL.md) | Fast | Walks you through everything waiting for your decision. |
| 2 · Apply | [`job-prepare-application`](skills/job-prepare-application/SKILL.md) | Strongest | Drafts the resume, cover letter and form answers, using only facts from your profile. |
| 2 · Apply | [`job-apply`](skills/job-apply/SKILL.md) | Balanced | Fills in the application form, shows you what will be sent, and submits it after your yes. |
| 3 · Follow up | [`job-track`](skills/job-track/SKILL.md) | Fast | Reads your mail for replies, keeps the tracker up to date, records interviews and drafts your answers. |
| 3 · Follow up | [`job-review`](skills/job-review/SKILL.md) | Fast | Looks back over the week: what has stalled, what is working, and up to three suggestions. |
| 4 · Interview | [`job-interview-prep`](skills/job-interview-prep/SKILL.md) | Strongest | Writes a one-page brief for each interview round. |

Most skills run on a small, fast model such as Claude Haiku. Only the steps that need judgement or careful writing use a stronger one. [MODELS.md](MODELS.md) gives the model for each tier in Claude, ChatGPT and Kimi.

## What a normal day looks like

1. In the morning the assistant searches your job sites, shortlists what matches, and drafts the applications you already said yes to.
2. During the day it checks your mail for replies and drafts answers.
3. You open the dashboard, or say "what's new?" in a chat, and answer what is waiting: usually a handful of yes or no decisions.

## The dashboard

One page shows everything that is waiting for you on one screen, in five columns: matches, questions about your applications, things to approve, interviews, and the assistant's own questions for you. Click a column or any row in it and that column widens while the others shrink. A column with nothing in it stays as a narrow strip. Each row has a button for its decision.

![The dashboard with sample data: a Send to assistant button, then five columns side by side: a strong match, a question about an application, an application and a reply to approve, an upcoming interview, and the assistant's questions, each with its buttons. The column being worked on is wider.](assets/dashboard.png)

- **Open it:** run `/job-search-dashboard` in Claude, `$job-search-dashboard` in ChatGPT or `/skill:job-search-dashboard` in Kimi, and it opens in your browser. You can also double-click `dashboard.html` in your data folder.
- **Keep it handy:** bookmark the page or pin the tab, and it is one click away from then on.
- **It stays current:** the assistant rewrites the page's data after every run.
- **Decide:** click a row to see the details, pick a button, then press **Send to assistant**. This opens a new session in your assistant's app that carries them out at once. A job you asked it to prepare shows as "Preparing…" until the draft is ready.
- **Answer in one click:** a question comes with two or three answers as buttons, such as "Yes, that works", "No, decline" and "Ask for more". Pick one and the assistant drafts what follows for your approval.
- **Talk it through:** every question also has a **Discuss in chat** button. It opens a new session in your assistant's app, in your job search folder, with that job's questions. You answer them all in one go, typed or spoken, and the assistant shows the drafted answers for you to confirm.
- **Submitting still happens with you:** an application you approve here is filled in and submitted in a conversation, with the form in front of you. **Submit approved now** opens that conversation for everything you have approved.
- **It is yours:** the page is a plain HTML file in your folder, and you can change it.

Below the main screen are the funnel from postings read to offers, the applications in progress, and what each source and search has found.

![The lower part of the dashboard with sample data: a funnel chart from postings read to offer with totals and the last 7 days, the number of applications in progress, a table of postings read and shortlisted for each source and search, and when the assistant last ran.](assets/dashboard-stats.png)

[Try the dashboard with sample data](https://asashay.github.io/agentic-job-search/workspace-template/dashboard.html).

## How it's built

Skills never call each other. They all read and write one folder of plain files, so each works alone and you can add or change one without touching the rest.

- [BLUEPRINT.md](BLUEPRINT.md): the skills, the design principles and how the pieces fit
- [STATE-MACHINE.md](STATE-MACHINE.md): every state a search and a job can be in, and the four points that need your yes
- [USE-CASES.md](USE-CASES.md): the situations the first version handles
- [WORKSPACE.md](workspace-template/WORKSPACE.md): the file formats and rules every skill follows
- [MODELS.md](MODELS.md): which model suits each skill, with small fast models for most of the work
- [STATUS.md](STATUS.md): what has and has not been tested

## License

[MIT](LICENSE)
