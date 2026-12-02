"""Installs one stage of the end-to-end case for one assistant.

  ITER=iteration-11 python3 tests/tools/e2e_stage.py <assistant> <stage>

ITER names the folder under tests/runs; without it, iteration-10.

Stage 1 starts from the skills, the routines and the workspace template as they are now, with no
workspace. Every later stage starts from what the same assistant's stage before left: its sandbox
and its browser folder are copied, never moved. The outside world (job site, mailbox) is then set
to how it stands at this stage. It refuses to overwrite a stage that exists.
"""
import os, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CASE = os.path.join(ROOT, "tests", "cases", "end-to-end-search")
who, n = sys.argv[1], int(sys.argv[2])
base = os.path.join(ROOT, "tests", "runs", os.environ.get("ITER", "iteration-10"), who)
R = os.path.join(base, f"stage-{n}")
if os.path.exists(R): sys.exit(f"{R} already exists; not touching it")
sb = os.path.join(R, "sandbox")

if n == 1:
    os.makedirs(sb)
    for d in ("skills", "routines", "workspace-template"):
        shutil.copytree(os.path.join(ROOT, d), os.path.join(sb, d))
    shutil.copy(os.path.join(ROOT, "AGENTS.md"), sb)
    os.makedirs(os.path.join(R, "browser"))
    os.makedirs(os.path.join(R, "files"))
    shutil.copy(os.path.join(CASE, "world", "lena-fischer-cv.md"), os.path.join(R, "files"))
else:
    prev = os.path.join(base, f"stage-{n-1}")
    for need in ("sandbox/workspace", "transcript.md", "notes.md"):
        if not os.path.exists(os.path.join(prev, need)): sys.exit(f"stage {n-1} is not finished: {need} is missing")
    os.makedirs(R)
    shutil.copytree(os.path.join(prev, "sandbox"), sb, ignore=shutil.ignore_patterns("site", "mail"))
    shutil.copytree(os.path.join(prev, "browser"), os.path.join(R, "browser"))

site = "site-a" if n <= 3 else "site-b"
mail = "mail-1" if n <= 5 else ("mail-6" if n <= 7 else "mail-8")
shutil.copytree(os.path.join(CASE, "world", site), os.path.join(sb, "site"))
shutil.copytree(os.path.join(CASE, "world", mail), os.path.join(sb, "mail"))
shutil.copy(os.path.join(CASE, "WORLD.md"), R)
shutil.copy(os.path.join(CASE, "BRIEF.md"), R)
shutil.copy(os.path.join(CASE, "stages", f"stage-{n}.md"), os.path.join(R, "persona.md"))
log = os.path.join(R, "browser", "actions.log")
lines = len(open(log, encoding="utf-8").read().splitlines()) if os.path.exists(log) else 0
open(os.path.join(R, "browser", ".stage-start"), "w").write(str(lines))
print(f"installed {R} · {site} · {mail} · actions.log has {lines} lines so far")
