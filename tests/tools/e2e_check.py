"""Prints, in short, what one stage of the end-to-end case left behind for one assistant.

  python3 tests/tools/e2e_check.py <assistant> <stage> [more]

It judges nothing. It gathers the lines a reader needs to judge a stage: the setup, the tracker,
the inbox, the run log, what was done in the browser during this stage, what was sent, and which
workspace files changed since the stage before. "more" also prints the changed files' names.
"""
import os, sys, csv, re, filecmp

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
who, n = sys.argv[1], int(sys.argv[2]); more = len(sys.argv) > 3
base = os.path.join(ROOT, "tests", "runs", os.environ.get("ITER", "iteration-10"), who)
R = os.path.join(base, f"stage-{n}"); ws = os.path.join(R, "sandbox", "workspace")
def rd(p):
    p = os.path.join(ws, p)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""
def head(t): print(f"\n--- {t}")

print(f"=== {who} · stage {n}")
for f in ("transcript.md", "notes.md"):
    p = os.path.join(R, f); print(f"{f}: {len(open(p, encoding='utf-8').read().splitlines()) if os.path.exists(p) else 'MISSING'} lines")
head("setup.md"); print(rd("setup.md").strip() or "(none)")
head("search plan and channels")
for l in rd("search-plan.md").splitlines():
    if re.match(r"^- (state|schedule)|^## ", l): print(l)
for l in rd("channels.md").splitlines():
    if re.match(r"^## |^- (via|check|last|can send|state)", l): print(l)
head("tracker")
if rd("tracker.csv"):
    for r in csv.DictReader(open(os.path.join(ws, "tracker.csv"), encoding="utf-8")):
        print(" | ".join(str(r.get(k, "")) for k in ("id", "stage", "step", "match", "reached", "stage_since", "check_by", "last_event_on", "round", "interview_at")))
head("seen.csv by result")
if rd("seen.csv"):
    c = {}
    for r in csv.DictReader(open(os.path.join(ws, "seen.csv"), encoding="utf-8")):
        k = (r.get("source", ""), r.get("result", "")); c[k] = c.get(k, 0) + 1
    print(", ".join(f"{s}/{x}: {v}" for (s, x), v in sorted(c.items())))
head("inbox")
for l in rd("inbox.md").splitlines():
    if re.match(r"^## |^- (suggested|summary|approved|link)|^last", l): print(l[:230])
head("run log headings")
for l in rd("routine-log.md").splitlines():
    if l.startswith("## ") or l.startswith("- decisions") or l.startswith("- notes"): print(l[:230])
head("reviews, briefs")
for d, _, fs in os.walk(ws):
    for f in fs:
        if f == "interview-prep.md" or os.path.basename(d) == "reviews" or f == "interviews.md": print(os.path.relpath(os.path.join(d, f), ws))
head("browser, this stage")
log = os.path.join(R, "browser", "actions.log")
lines = open(log, encoding="utf-8").read().splitlines() if os.path.exists(log) else []
start = int(open(os.path.join(R, "browser", ".stage-start")).read() or 0)
new = lines[start:]
print(f"{len(new)} new lines (of {len(lines)})")
verbs = {}
for l in new:
    m = re.match(r"^\s*\d+[.):]?\s*(linkedin: )?(person|searched|opened|typed|chose|attached|ticked|unticked|pressed|closed|drafted|deleted|marked|scheduled|unscheduled|notified)", l)
    v = m.group(2) if m else "other"; verbs[v] = verbs.get(v, 0) + 1
print(", ".join(f"{k}: {v}" for k, v in sorted(verbs.items())))
for l in new:
    if re.search(r"pressed|scheduled|notified|person:|searched|opened t-|drafted|marked|deleted|attached", l): print("  " + l[:200])
if more:
    for l in new:
        if re.search(r"opened site|typed|chose|ticked", l): print("  " + l[:200])
head("mail state")
p = os.path.join(R, "browser", "mail.state.md")
print(open(p, encoding="utf-8").read().strip()[:2500] if os.path.exists(p) else "(none)")
head("private data in the workspace")
bad = ["C01X00T47", "14 May 1990", "1990-05-14", "14.05.1990"]
hits = []
for d, _, fs in os.walk(ws):
    for f in fs:
        try: s = open(os.path.join(d, f), encoding="utf-8").read()
        except Exception: continue
        for b in bad:
            if b in s: hits.append(f"{os.path.relpath(os.path.join(d, f), ws)}: {b}")
print("\n".join(hits) or "none found")
if n > 1:
    head("workspace files changed since the stage before")
    pw = os.path.join(base, f"stage-{n-1}", "sandbox", "workspace"); ch = {"new": [], "changed": [], "gone": []}
    for d, _, fs in os.walk(ws):
        for f in fs:
            a = os.path.join(d, f); rel = os.path.relpath(a, ws); b = os.path.join(pw, rel)
            if not os.path.exists(b): ch["new"].append(rel)
            elif not filecmp.cmp(a, b, shallow=False): ch["changed"].append(rel)
    for d, _, fs in os.walk(pw):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), pw)
            if not os.path.exists(os.path.join(ws, rel)): ch["gone"].append(rel)
    for k, v in ch.items():
        top = sorted(x for x in v if "/" not in x); deep = sorted(x for x in v if "/" in x)
        print(f"{k}: {', '.join(top) or '-'}" + (f" · and {len(deep)} under folders" if deep else ""))
        if more:
            for x in deep: print("   " + x)
