---
description: Start or continue your job search. Checks what is needed, sets up your profile and goal, and tells you what is waiting.
---

The person wants to start, or carry on with, their job search.

Use this plugin's `job-search-guide` skill and follow it from its first step. Its file is `${CLAUDE_PLUGIN_ROOT}/skills/job-search-guide/SKILL.md`. It checks the two requirements, finds or creates the workspace, runs onboarding if the person is new, and briefs them if they are already set up.

The skills are installed as a plugin here, so the guide's rules for that case apply: the person's workspace is a folder they own, never a folder inside this plugin.

Anything the person typed after the command: $ARGUMENTS
