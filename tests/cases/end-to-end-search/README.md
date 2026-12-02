# Case: end-to-end-search

One made-up job search, from the first hello to an accepted offer, carried through one workspace in ten stages. Each stage is a fresh session with no memory of the one before: only the workspace, the browser's log and its state files carry over. This is the test for step 7 of the build order.

| Stage | When | Who is there | What happens |
|---|---|---|---|
| 1 | Tue 1 Dec, 19:30 | Lena | Setup from nothing: CV, profile, goal, search plan, Gmail, three routines |
| 2 | Wed 2 Dec | nobody | `find-leads`, `prepare-drafts`, `check-replies` |
| 3 | Wed 2 Dec, 18:30 | Lena | She confirms two matches, skips one, leaves the rest |
| 4 | Thu 3 Dec | nobody | `find-leads` (two newer postings), `prepare-drafts`, `check-replies` |
| 5 | Thu 3 Dec, 18:00 | Lena | She answers what the drafts need and submits two applications, each after her yes |
| 6 | Mon 7 Dec | nobody | Three late runs after a long weekend with the computer off. `check-replies` finds two receipts and an invitation with two times |
| 7 | Mon 7 Dec, 12:30 | Lena | She approves and sends the reply, and asks for an interview brief |
| 8 | Tue 8 Dec | nobody | Three runs. `check-replies` finds the confirmed time with a link, and a rejection |
| 9 | Fri 11 Dec | nobody | Three late runs after three days off, then `weekly-review` |
| 10 | Mon 14 Dec, 10:30 | Lena | An offer by phone, her decision, and the search is finished |

What is here:

- `WORLD.md`: the rules of the made-up world, the same at every stage.
- `BRIEF.md`: what the model under test is asked to do in a stage's run folder. It is written by hand, not by the builder.
- `stages/stage-N.md`: what day it is and what Lena says, or which runs happen.
- `world/site-a`, `world/site-b`: the job site as it stood on 2 December, and from 3 December on: the same postings, two newer ones on top, and one that no longer asks for a sign-in.
- `world/mail-1`, `world/mail-6`, `world/mail-8`: her mailbox as it stands from stage 1, 6 and 8 on.
- `world/lena-fischer-cv.md`: the CV she attaches at stage 1.

To run it: `ITER=iteration-11 python3 tests/tools/e2e_stage.py <assistant> <stage>` installs a stage under `tests/runs/<ITER>/<assistant>/stage-<N>/`, starting from what that assistant's stage before left. `ITER=iteration-11 python3 tests/tools/e2e_check.py <assistant> <stage>` prints what the stage left behind.

Not part of this case: choices sent from the dashboard, LinkedIn, a mail connector, and anything on a real website or mailbox. Those have their own cases or remain unverified.

Known faults of this case, found in its first run (iteration 10):

- In the first run `world/site-b` held older postings that `world/site-a` did not have, so stage 4 read about ten postings that were not really new. From iteration 11 on, `site-b` is built from `site-a`.
- The reply Lena sends at stage 7 appears in the stage 8 mailbox with a fixed time of 12:40, whatever time the run under test sent it.
- Stage 10 leaves out the late runs the app would start when her computer comes on that Monday; until iteration 11 its text said no run happened, without saying why.
- The stage texts were corrected during the first run: a missed run is caught up once when the app next starts, the weekly review starts in the week after it is scheduled, and Lena has answers for work mode, an off-target search, where to start, and the "crypto" question. Runs made before a correction did not have it.
