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
