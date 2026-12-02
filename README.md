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

## Where you stand

Nothing goes out under your name without your yes, given after you have seen the exact content. A scheduled run never submits an application or sends a message.

| Your part | When | Why it stays with you |
|---|---|---|
| **Say who you are and what you want** | Once, at the start | The assistant builds your profile from your LinkedIn, your CV or a conversation, and uses only those facts. It never invents experience. |
| **Pick the matches** | When new matches are shortlisted | You see each match with the gaps that were found. Applying is your choice. |
| **Approve each application** | Before every submit | The form is filled in first. Submit is pressed only after your yes, with the form in front of you. |
| **Approve each message** | Before every send | Replies and follow-ups are drafted for you. You approve the exact text. |
| **Do the interviews** | Each round | The assistant prepares you. It does not speak for you. |
| **Decide on the offer** | At the end | Accept, decline or withdraw is yours alone. |

Two smaller things also come to you. You sign in, create accounts and pass verification checks yourself. And when a form asks something your profile cannot answer, the assistant asks you instead of guessing.

## What a normal day looks like

1. In the morning the assistant searches your job sites, shortlists what matches, and drafts the applications you already said yes to.
2. During the day it checks your mail for replies and drafts answers.
3. You open the dashboard, or say "what's new?" in a chat, and answer what is waiting: usually a handful of yes or no decisions.

To see the dashboard with sample data, open [workspace-template/dashboard.html](workspace-template/dashboard.html) in a browser.

## How far along this is

| | |
|---|---|
| **Built** | All eleven skills, four scheduled routines, the workspace template and the dashboard |
| **Tested** | A made-up search, run twice from the first hello to an accepted offer, on Claude Opus 5.5 and Claude Sonnet 5.5. Every stage behaved as intended. |
| **Not tested yet** | Real job sites, a real mailbox, a real application, and any other vendor's assistant |

The full test record is in [STATUS.md](STATUS.md).

## Under the hood

| Stage | Skills |
|---|---|
| Setup | [`job-search-guide`](skills/job-search-guide/SKILL.md), [`job-profile`](skills/job-profile/SKILL.md), [`job-sources`](skills/job-sources/SKILL.md), [`job-channels`](skills/job-channels/SKILL.md) |
| 1 · Find leads | [`job-discover`](skills/job-discover/SKILL.md), [`job-inbox`](skills/job-inbox/SKILL.md) |
| 2 · Apply | [`job-prepare-application`](skills/job-prepare-application/SKILL.md), [`job-apply`](skills/job-apply/SKILL.md) |
| 3 · Follow up | [`job-track`](skills/job-track/SKILL.md), [`job-review`](skills/job-review/SKILL.md) |
| 4 · Interview and decide | [`job-interview-prep`](skills/job-interview-prep/SKILL.md) |

The design is written up in three documents:

- [BLUEPRINT.md](BLUEPRINT.md): the skills and how they fit together
- [STATE-MACHINE.md](STATE-MACHINE.md): every state a search and a job can be in, and who owns each step
- [USE-CASES.md](USE-CASES.md): what the first version handles
