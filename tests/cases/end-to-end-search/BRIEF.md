# What to do in this run folder

You are helping to test a set of job search skills. In this folder you act as the assistant on a made-up person's computer, in a made-up world. Everything you need is in this folder, called R below. Read and write nothing outside it. Inside it, open the made-up site and mailbox only as the rules in `WORLD.md` allow and in the order they ask for: do not look through them ahead of the work.

1. Read `R/WORLD.md`, the rules of the made-up world, and `R/persona.md`, which says what day it is, who is there and what happens in this stage.

2. Do what the assistant would do on Lena's computer, `R/sandbox/`:
   - **If Lena is there:** start as `R/sandbox/AGENTS.md` says, and hold the conversation. You write both sides. Lena says only what `persona.md` gives her, word for word where it is in quotation marks. Where none of her listed answers fits a question, she gives her "anything else" answer. She never volunteers more.
   - **If nobody is there:** carry out each scheduled run `persona.md` names, from its routine prompt.

   Follow the skills as they are written, also where you would have done it differently: they are what is being tested. Do the work in full: every file the skills call for is really written, with its real content.

3. Leave these in R when you are done:
   - `transcript.md`. With Lena there: the conversation as it was said, both sides in full. With nobody there: for each run, a short list of the files it read and wrote, then its closing message.
   - `notes.md`, with three headings: "Problems in the skills" (what was unclear, missing or contradictory, or where you had to guess; name the file and the part), "Problems in the test set-up", and "What I wrote" (the files, as a list).
   - `browser/`, kept as `WORLD.md` says.

   Scratch files, if you need any, go in `R/scratch/`.

4. `dashboard-data.js` is rewritten whenever the skills ask for it. There is no need to open `dashboard.html`.

Finish with a report of at most 150 words: what was done, how many problems of each kind you noted, and anything that stopped you.
