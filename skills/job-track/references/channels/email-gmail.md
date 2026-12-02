# Gmail
- reads: a Gmail or Google Workspace mailbox
- reached through: a mail connector if the assistant has one, otherwise mail.google.com in the person's browser
- checked against the live site: not yet. Written from general knowledge; the first test read is the check

## Getting there

- **Through a connector:** the channel's `via` line says `mail connector`. Use the connector's search and read tools. It works without the browser open, which is why it is preferred. Check what it can do before promising anything: some connectors read and create drafts but cannot send.
- **Through the browser:** open `https://mail.google.com`. Signed in, the page shows the inbox list and a search box at the top. Signed out, it shows Google's sign-in page or a "Choose an account" list; that is the person's to do. If several accounts are signed in, the address at the top right must be the one on the channel's `account` line.

## Finding job-related messages

Search; do not scroll the inbox. Gmail's search box, and most connectors, take the same terms:

| To find | Search |
|---|---|
| Everything since the last check | `after:2026/12/01` (a date, in the mailbox's own time zone). Use the day of the last check, not the day after, and drop what was already recorded |
| Mail from one company | `after:2026/12/01 ("Acme" OR from:acme.example)`. Always search the name; add the domain where a contact or an earlier message has shown it. Mail that uses the company's name from some other domain is worth a second look before it is believed |
| Mail from one person | `after:2026/12/01 from:dana.whitfield@acme.example` |
| Mail sent by application systems | `after:2026/12/01 from:(greenhouse.io OR lever.co OR ashbyhq.com OR myworkday.com OR smartrecruiters.com)` |
| New approaches from recruiters | `after:2026/12/01 (recruiter OR recruiting OR "talent acquisition" OR "job opportunity" OR "open role" OR "your profile" OR "your background")` |
| Applications made before this was set up, in the test read only | `after:2026/11/17 subject:("your application" OR "application received" OR "thank you for applying")` |
| Only a label | add `label:job-search` |

- Run the searches `job-track` names: one per company, one per contact whose address is at another domain, one for the application systems, and one for new approaches. On a mailbox with a `scope` label, add the label to each.
- The approach search is narrow on purpose. "Interview" or "your application" on their own bring up private mail, such as a newsletter or a permit, and mail about tracked jobs is already found by company and sender.
- Leave out promotions and social mail with `-category:promotions -category:social`, unless the person's job mail lands there.
- The result list shows sender, subject and the first words. Decide from those whether to open a conversation. Do not open one that is plainly something else.

## The key

Each message has an ID and each conversation a thread ID. Through a connector both come with the message. In the browser the conversation's address ends with its ID, after `#inbox/` or `#search/…/`. Write the key as `email-gmail:<thread id>:<message id>`; where only the thread ID can be read, use the thread ID with the message's date and time.

## Reading one message

- A conversation opens with its messages in order, older ones folded. Open the newest and any others not yet recorded.
- Take: who sent it (name and address), when, the subject, and the text. Leave out the quoted earlier messages, signatures and legal footers.
- **A calendar invitation** shows as a box above the text with the date, time, place and guests. Read it there. Do not press Yes, No or Maybe: answering an invitation is a reply, and it is the person's.
- **Attachments** are named under the message. Note the names.
- **In the browser, opening a conversation marks it as read.** Gmail offers "Mark as unread" in the toolbar above the conversation; use it to put the conversation back as it was, and nothing else there. Through a connector, reading does not mark anything.

## Drafting a reply

- **Through a connector:** create a draft as a reply in the same thread, to the sender only, with the approved text.
- **In the browser:** open the conversation, press "Reply" under the newest message, and type the text into the box that opens. Gmail saves it as a draft by itself. Check the "To" line names only the person the message came from; use "Reply", never "Reply all", unless the approved reply names the others.
- Do not change the subject. Do not add a signature; the mailbox adds the person's own if they have one.
- A scheduled run puts nothing into the mailbox. The draft's text is kept in the workspace until the person has approved it, and it is put in here when it is sent.

## Sending

Only in a conversation with the person, after their yes for that text.

- **In the browser:** the blue "Send" button under the reply box. Afterwards the sent message shows as the newest in the conversation, and "Message sent" appears at the bottom left for a few seconds.
- **Through a connector that can send:** send the draft, then read the thread again to see the message in it.
- **Through a connector that cannot send:** the draft is in their Drafts folder. Ask them to open it and press Send, and record it as sent when they say they have.

## Never do here

Archive, Delete, Report spam, Mark as read, Snooze, Move to, Labels, Star, Mute, "Unsubscribe", "Block", the Yes / Maybe / No buttons on an invitation, and "Reply all" where "Reply" was meant. Do not open Settings, filters or forwarding. Do not empty or clean up Drafts; delete only a draft you made yourself that the person discarded.

## If it does not match

- **The search box does not take `after:`**, or a connector returns an error for it: read the newest messages in the scope and stop at the first one older than the last check.
- **A sign-in page or "Verify it's you":** stop this channel and keep one `problem` item open for it.
- **The wrong account is showing:** stop; do not switch accounts yourself.
- **Results are empty where mail is expected**, such as a company the person says has written: say so in the run's entry. Do not widen the search to the whole mailbox on your own.
