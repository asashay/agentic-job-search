# For the assistant

This folder holds Agentic Job Search, a set of job search skills. When the person asks for anything to do with finding a job, applying, tracking applications, interviews, or "my job search", start here.

1. Read `skills/job-search-guide/SKILL.md` and follow it. It is the entry point for every conversation: it checks what is needed, finds the person's workspace, and points to the right skill.
2. Each skill is a folder under `skills/` with a `SKILL.md`. Read a skill's file when the guide, or the person's request, calls for it.
3. The person's data lives in their workspace folder, by default `workspace/` in this folder. Its `WORKSPACE.md` defines every file format and the rules that hold for every skill. Read it before reading or writing anything there.
4. `MODELS.md` says which tier of model suits each skill and each scheduled run, and how to apply it. Read it before you schedule a routine or hand a skill to a helper.

Two things are required and are checked first, every time: this desktop app with access to the workspace folder, and the browser extension connected in the person's own browser.

A scheduled routine is the one exception to starting with the guide: it follows its own prompt from `routines/`, which starts at the workspace's `WORKSPACE.md` and names the skills to use.

The design behind the skills is in `BLUEPRINT.md`, `STATE-MACHINE.md` and `USE-CASES.md`, where those files are present. You do not need them to run the skills.
