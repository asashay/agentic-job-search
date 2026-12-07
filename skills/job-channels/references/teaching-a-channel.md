# Teaching a channel

Use this when the person names a place messages arrive that has no recipe, such as another mail service, a job site's own message box or a recruiter's portal, or when a recipe no longer fits the page. You work the instructions out on the live page, with the person there, and save them as a recipe in their workspace so that every later run can follow them.

The result is two things: a recipe file in the workspace's `recipes/` folder, and a channel entry in `channels.md` that names it.

## Before you start

- **Is it really a new place?** Messages from most job sites and application systems also arrive by email. If the email channel already picks them up, a second channel adds little.
- **Can it be read at all without changing things?** A message box where every opened message is shown to the sender as read, with no way back, is a poor channel. Say so; the person decides.
- **Does the site allow it?** Check its terms before reading anything. If they forbid or restrict automated use, give the warning from step 3 of `../../job-sources/SKILL.md` and go on once the person has said they accept the risk. If you cannot find the terms, say so in a line.

## Work through the page

The person signs in. Then answer these in order; each answer becomes one section of the recipe. The headings are in `../../job-track/references/channels/README.md`.

1. **Getting there.** What address shows the messages? What does the page look like signed out?
2. **Finding job-related messages.** Is there a search, and can it be limited by date or sender? If there is only a list, how is it ordered, and where is each message's date? This decides how a run knows where to stop.
3. **The key.** What identifies one conversation for good: an ID in its address is best. What identifies one message inside it?
4. **Reading one message.** Does opening it change anything: mark it as read, tell the sender? Can that be put back? What is shown: sender, date, text, attachments?
5. **Drafting a reply.** Can a reply be left unsent in the conversation? If not, the draft lives only in the workspace and is typed in when it is sent.
6. **Sending.** Which button sends? Does pressing Enter send? How does a sent message show?
7. **Never do here.** Which buttons change something: archive, delete, accept, decline, connect, report?
8. **If it does not match.** What would show that the page has changed, or that the account has been limited?

Open as few conversations as it takes: one or two that the person points to. If something the recipe needs was not seen, write "not seen on <date>" for it instead of describing what you expect.

## Write the recipe

Save it as `recipes/<name>.md` in the workspace, with the headings from the recipes README and the date in its header:

```markdown
# Proseware candidate portal
- reads: the "Messages" page of the person's Proseware candidate account
- reached through: the browser
- checked against the live site: 2026-12-01, with the person, during setup
```

Keep it short and concrete: the names of things as the page shows them, and what you actually saw today.

## Fixing a built-in recipe

If a built-in recipe no longer matches the site, do not edit the file in the skills folder. Save a corrected copy under the same name in the workspace's `recipes/`; it takes over from the built-in one. Say at the top what changed and when.

Then go back to the main skill at "The test read". A taught channel is tested and saved like any other.
