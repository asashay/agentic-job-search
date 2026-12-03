---
name: job-search-dashboard
description: Open the person's job search dashboard in their web browser. Use when they ask to see, open or show the dashboard for the job search in this repository.
---

The person wants to see their job search dashboard.

1. Find their data folder. In the repository root (the folder that contains `AGENTS.md`), read `workspace-location.txt` if it exists: it holds the full path of the data folder. Otherwise use the `workspace` folder in the repository root. If the skills are installed as a plugin, look instead for the folder that contains `WORKSPACE.md` among the folders this session has open. If neither exists, say that setup has not been run yet and offer to run it. Do not open the sample dashboard in `workspace-template` in its place.
2. Open `dashboard.html` from that folder in the person's default web browser: `open` on macOS, `start ""` on Windows, `xdg-open` on Linux, each followed by the file's full path in quotes. Do not show it in a preview pane, which cannot read the data file next to the page. If you cannot run a command on their computer, do not try another way: give the file's full path and ask them to double-click it.
3. Tell them it is open, give the file's full path, and say they can bookmark the page or pin the tab in their browser to keep it one click away. Do not change their browser's bookmarks or settings yourself.

Open the page only. Do not start a run, and do not change any file.
