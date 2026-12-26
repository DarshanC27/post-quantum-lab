"""Build the site from data/*.json (one file for each project). Python standard library only.

    python tools/build.py              write every page
    python tools/build.py --check      fail if a page is out of date, a link is broken or a number has no source
    python tools/build.py --collect P06 P09    first copy the data and pages of these projects from the folders next to this one
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stamps

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://darshanc27.github.io/post-quantum-lab/"
CODE = "https://github.com/DarshanC27/"
esc = lambda s: html.escape(str(s), quote=True)
text = lambda s: re.sub(r"(?<![\w-])-O\w\b", r'<span class="nb">\g<0></span>', esc(s))  # a compiler flag stays on one line

# The words on each stamp, and a short question and answer for the front page where the project's own are long.
# Every number in them must appear in the project's own data: problems() checks that.
FACE = json.loads((ROOT / "data/faces.json").read_text(encoding="utf-8"))
THEMES = [("Devices and their code", ["P01", "P04"]), ("Keys, certificates and names", ["P02", "P03", "P10"]),
          ("Private conversations", ["P06", "P07", "P08"]), ("Space", ["P05", "P09"])]
FOLDERS = {"P01": "P01-secure-boot", "P02": "P02-key-tester", "P03": "P03-merkle-ca", "P04": "P04-constant-time", "P05": "P05-space-network",
           "P06": "P06-ratchet", "P08": "P08-tls-monitor", "P09": "P09-cubesat-rekey", "P10": "P10-dnssec-testbed"}
STORIES = {"P01": "Beep and the Naughty Book", "P02": "The Six Judges and the Wobbly Key", "P03": "The Name Tag Tree", "P04": "Chef Cat and the Secret Cookie",
           "P05": "The Space Post Office", "P06": "The Key That Keeps Changing", "P08": "The Watchful Owl", "P09": "A New Key for Little Star", "P10": "The Library with Giant Stamps"}

HOME_LINK = """.home { position: absolute; left: 22px; top: 18px; font-size: 17px; color: var(--ink); text-underline-offset: .2em; }
.home:focus-visible { outline: 4px solid #1F5FBF; outline-offset: 4px; }
@media (max-width: 900px) { .home { position: static; display: block; margin-bottom: 6px; } }
"""


def collect():
    for pid in [a for a in sys.argv if a in FOLDERS] or FOLDERS:
        src = ROOT.parent / FOLDERS[pid]
        p = json.loads((src / "project.json").read_text(encoding="utf-8"))
        out = ROOT / p["slug"]
        out.mkdir(exist_ok=True)
        for a, b in (("results.html", "results.html"), ("story.html", "story.html"), ("docs/architecture.svg", "architecture.svg")):
            shutil.copyfile(src / a, out / b)
        story = (out / "story.html").read_text(encoding="utf-8")
        assert story.count("<header><h1>") == 1 and story.count("</style>") == 1, src
        story = story.replace("<header><h1>", '<header><a class="home" href="./">About this project</a><h1>').replace("</style>", HOME_LINK + "</style>")
        (out / "story.html").write_text(story, encoding="utf-8", newline="\n")
        (ROOT / f"data/{pid}.json").write_text(json.dumps(p, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def load():
    found = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "data").glob("P*.json"))]
    return {p["id"]: p for p in found}


def stamp(p, link=None, label=True, name=True):
    """A perforated stamp. With a link it is a door to the project's page; the name lets the browser carry it from page to page."""
    pid = p["id"]
    f = FACE[pid]
    art = stamps.stamp(pid, f["value"], f["unit"], f["name"])
    inner = f'<span class="lift"{f""" style="view-transition-name:stamp-{pid}" """.rstrip() if name else ""}><span class="paper">{art}</span></span>'
    if link:
        return f'<a class="stamp" href="{esc(link)}"' + (f' aria-label="{esc(f["name"])}. {esc(f["value"])} {esc(f["unit"])}"' if label else ' aria-hidden="true" tabindex="-1"') + f">{inner}</a>"
    return f'<span class="stamp" role="img" aria-label="Stamp: {esc(f["name"])}. {esc(f["value"])} {esc(f["unit"])}">{inner}</span>'


def blank(pid):
    """The space on the sheet for a stamp that is not finished."""
    f = FACE[pid]
    return (f'<span class="stamp unissued" role="img" aria-label="{esc(f["name"])}: not yet issued"><span class="lift"><span class="paper"><span class="empty"><b>{esc(f["name"])}</b>Not yet issued</span></span></span></span>')


def shell(title, description, body, depth=0, path=""):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}assets/share.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#cfe5f8">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/HammersmithOne.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<header class="top wrap"><a class="site" href="{up or './'}">Post-Quantum Lab</a><nav aria-label="Main"><a href="{up or './'}#questions">Questions</a><a href="{up or './'}#rules">Method</a><a href="https://github.com/DarshanC27/post-quantum-lab">GitHub</a></nav></header>
<main id="main">
{body}
</main>
<footer><div class="wrap"><div><h2>Found a mistake?</h2><p>Open an issue in the project's repository, with the command you ran and what you saw. Corrections are welcome.</p></div>
<div><p>Made by Darshan Chabbi.<br><a href="{CODE[:-1]}">github.com/DarshanC27</a></p><p>The code is under the MIT licence. This is study work: don't use it to protect anything real.</p></div></div></footer>
</body>
</html>
"""


WORDS = "no one two three four five six seven eight nine ten".split()


def home(ps):
    issued, total = len(ps), sum(p["tests"]["passed"] for p in ps.values())
    sheet = "".join(f"<li>{stamp(ps[k], ps[k]['slug'] + '/') if k in ps else blank(k)}</li>" for k in FACE)
    dots = "".join(f'<i style="background:{stamps.ART[k][0]}"></i>' for k in FACE)
    themes = ""
    for name, ids in THEMES:
        items = ""
        for k in ids:
            if k not in ps:
                continue
            p = ps[k]
            items += (f'<li class="q">{stamp(p, p["slug"] + "/", False, False)}<div><h3><a href="{p["slug"]}/">{esc(ask(p))}</a></h3><p>{text(brief(p))}</p>'
                      f'<p class="go"><a href="{p["slug"]}/results.html">Results</a><a href="{p["slug"]}/story.html">Picture story</a><a href="{CODE}{p["slug"]}">Code</a></p></div></li>')
        if items:
            themes += f'<section class="theme"><h2>{esc(name)}</h2><ul>{items}</ul></section>'
    n = WORDS[issued]
    body = f"""<section class="hero wrap">
<h1>{n.capitalize()} question{"s" * (issued != 1)} about <span class="nb">post-quantum</span> cryptography, answered by experiment</h1>
<p class="lead">Every stamp is a finished project: a working program, its tests, a report, and a picture story for a <span class="nb">five-year-old</span>. The number on it was measured by the program.</p>
<div class="sheet"><ol>{sheet}</ol><p class="margin"><span>Post-Quantum Lab, first issue, December 2026</span><span class="dots" aria-hidden="true">{dots}</span><span>Tests passed on this sheet: <b>{total:,}</b></span></p></div>
</section>
<section class="band paperband" id="questions"><div class="wrap themes">{themes}</div></section>
<section class="band"><div class="wrap">
<h2>Each project is told twice</h2>
<p>Once for engineers, with every number and its limits. Once for a child, with the same steps in the same order. If the second one doesn't work, the idea isn't clear enough yet.</p>
{twice(ps["P01"])}
</div></section>
<section class="band paperband" id="rules"><div class="wrap">
<h2>How the numbers were made</h2>
<div class="rules">
<p><b>From saved runs only.</b> Every number here comes from a run that is saved in the project's repository, and the pages are built from those files.</p>
<p><b>Tests that can fail.</b> Each project breaks something on purpose and checks that its tests notice.</p>
<p><b>One command.</b> <code>python run.py</code> repeats the whole experiment. <code>python run.py tests</code> repeats only the tests. Both need Python and Docker.</p>
<p><b>Closed networks.</b> Everything runs in containers that can reach each other and nothing else. No real service is ever tested.</p>
<p><b>A zero is a limit.</b> Where a random search found nothing, the report says how rare a problem could still be.</p>
<p><b>Other people's code.</b> Where a result points at a weakness in someone else's software, the public report gives only the count.</p>
</div></div></section>"""
    return shell("Post-Quantum Lab", f"{n.capitalize()} project{"s" * (issued != 1)} on post-quantum cryptography, each with working code, tests, a report and a picture story.", body)


def ask(p):
    return FACE[p["id"]].get("question") or p["question"]


def brief(p):
    """The short answer: the one in faces.json, or the first sentences of the project's own."""
    if FACE[p["id"]].get("short"):
        return FACE[p["id"]]["short"]
    out = ""
    for sentence in re.split(r"(?<=[.!?]) (?=[A-Z0-9])", p["answer"]):
        if len(out) > 90:
            break
        out += " " + sentence
    return out.strip()


def twice(p):
    """The same experiment in both voices. The bars are read from the project's own data."""
    d = stamps.d
    before, after = (int(x) for x in re.fullmatch(r"(\d+) to (\d+)", FACE["P01"]["value"]).groups())
    levels = [("No protection", before), ("Bootloader only", p["levels"][1]), ("Signature check too", after)]
    bars = "".join(f'<div>{esc(a)}<span>{f"""<i style="width:{v / before * 78:.1f}%"></i>""" if v else ""}<b>{v}</b></span></div>' for a, v in levels)
    scene = d.g(150, 214, .86, d.robot(d.BLUE, "wow", "down")) + d.g(322, 214, .84, d.animal("raccoon", "sneaky", pose="point"), flip=True)
    return (f'<div class="twice"><div><h3>Can one skipped instruction get bad firmware started?</h3><div class="mini">{bars}</div><p>Single faults that started a bad image, out of every possible one in the start-up and decision code, compiled with <span class="nb">-O0</span>.</p>'
            f'<p class="go"><a href="{p["slug"]}/results.html">See the results</a></p></div>'
            f'<div class="child"><h3>Rocky gives Beep one poke. Will Beep read the naughty book?</h3><svg viewBox="0 0 460 226" role="img" aria-label="Rocky the raccoon pokes Beep the robot">{scene}</svg>'
            f'<p class="go"><a href="{p["slug"]}/story.html">Read {esc(STORIES["P01"])}</a></p></div></div>')


def project(p, ps):
    t, order = p["tests"], list(ps)
    i = order.index(p["id"])
    date = "{2} {1}|{0}".format(*(lambda y, m, d: (y, "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()[int(m) - 1], int(d)))(*t["date"].split("-")))
    mark = stamps.postmark(f"{t['passed']} TESTS PASSED", date, "POST-QUANTUM LAB", "ring")
    li = lambda xs: "".join(f"<li>{text(x)}</li>" for x in xs)
    door = lambda q, word: f'<a href="../{q["slug"]}/">{stamp(q).replace(" role=\"img\"", "")}<span><small>{word}</small><span class="t">{esc(ask(q))}</span></span></a>'
    skipped = f", {t['skipped']} skipped" if t["skipped"] else ""
    body = f"""<div class="wrap"><section class="envelope">
<div><h1>{esc(ask(p))}</h1><p class="lead">{text(p["answer"])}</p>
<p class="buttons"><a class="button" href="results.html">See the results</a><a href="story.html">Read the picture story</a><a href="{CODE}{p["slug"]}">Get the code</a></p></div>
<div class="franking">{stamp(p)}{mark}</div>
</section></div>
<section class="band"><div class="wrap"><dl class="numbers">{"".join(f'<div><dt>{text(h["label"])}</dt><dd>{esc(h["value"])}</dd></div>' for h in p["headline"])}</dl></div></section>
<section class="band paperband"><div class="wrap"><h2>How it works</h2><p>{esc(p["tagline"].rstrip("."))}.</p>
<div class="plan" tabindex="0" role="region" aria-label="Architecture picture"><img src="architecture.svg" alt="{esc(p["title"])}: the parts and the numbered steps between them"></div>
<ol class="steps">{li(p["steps"])}</ol></div></section>
<section class="band"><div class="wrap pair"><div><h2>What it doesn't show</h2><ul>{li(p["limits"])}</ul></div>
<div><h2>Run it yourself</h2><pre tabindex="0">git clone {CODE}{p["slug"]}
cd {p["slug"]}
{esc(t["command"])}</pre><p>You need Python 3 and Docker. The last run had {t["passed"]} tests passed, {t["failed"]} failed{skipped}. The <a href="{CODE}{p["slug"]}/blob/main/REPORT.md">report</a> explains each one.</p>
<dl class="made"><dt>Algorithms</dt><dd>{esc(", ".join(p["algorithms"]))}</dd><dt>Standards and drafts</dt><dd>{esc(", ".join(p["standards"]))}</dd><dt>Built with</dt><dd>{esc(", ".join(p["stack"]))}</dd></dl></div></div></section>
<section class="band paperband"><nav class="wrap next" aria-label="Other projects">{door(ps[order[i - 1]], "Previous")}{door(ps[order[(i + 1) % len(order)]], "Next")}</nav></section>"""
    return shell(f"{p['title']} | Post-Quantum Lab", p["tagline"], body, 1, p["slug"] + "/")


def lost():
    page = shell("Page not found | Post-Quantum Lab", "This page does not exist.", '<div class="wrap" style="padding-bottom:120px;padding-top:40px"><h1>Return to sender</h1><p class="lead">There is no page at this address. The projects are all on the front page.</p><p class="buttons"><a class="button" href="/post-quantum-lab/">Go to the front page</a></p></div>')
    return page.replace('"assets/', '"/post-quantum-lab/assets/').replace('href="./', 'href="/post-quantum-lab/')


def readme(ps):
    rows = "\n".join(f'| [{ask(p)}]({SITE}{p["slug"]}/) | [{p["slug"]}]({CODE}{p["slug"]}) | {p["tests"]["passed"]} passed |' for p in ps.values())
    return f"""# Post-Quantum Lab

{WORDS[len(ps)].capitalize()} project{"s" * (len(ps) != 1)} about post-quantum cryptography. Each one asks a question and answers it with a working program,
tests, a report and a picture story for a five-year-old.

**Website: <{SITE}>**

| Question | Code | Tests |
|---|---|---|
{rows}

## This repository

This is the website. It is plain HTML and CSS, written by one Python script with no dependencies.

    python tools/build.py            # write every page from data/
    python tools/build.py --check    # what the automatic check runs: pages up to date, links work, numbers have a source

`data/P01.json` and the others are copies of each project's own `project.json`. `data/faces.json` holds the words on the stamps.
`tools/stamps.py` and `tools/drawing.py` draw the pictures.

The code is under the MIT licence. The fonts, Hammersmith One and Cabin, are under the SIL Open Font Licence (see `assets/`).
"""


def pages(ps):
    out = {"index.html": home(ps), "404.html": lost(), "README.md": readme(ps)}
    for p in ps.values():
        out[p["slug"] + "/index.html"] = project(p, ps)
    return out


def problems(ps, out):
    bad = []
    for pid, p in ps.items():
        said = json.dumps(p, ensure_ascii=False)
        if FACE[pid]["value"] not in said:
            bad.append(f"{pid}: the value on the stamp, {FACE[pid]['value']!r}, is not in the project's data")
        numbers = lambda s: set(re.findall(r"\d[\d,.]*\d|\d", s))
        for number in sorted(numbers(" ".join(str(v) for v in FACE[pid].values())) - numbers(said)):
            bad.append(f"{pid}: {number} on the front page is not in the project's data")
        if p["tests"]["failed"] or not p["tests"]["passed"]:
            bad.append(f"{pid}: its tests did not all pass")
    for name, text in out.items():
        file = ROOT / name
        if not file.is_file() or file.read_text(encoding="utf-8") != text:
            bad.append(f"{name} is out of date: run python tools/build.py")
    for file in [*ROOT.glob("*.html"), *ROOT.glob("*/*.html")]:
        text = file.read_text(encoding="utf-8")
        ids = set(re.findall(r'\bid="([^"]+)"', text))
        for link in re.findall(r'(?:href|src)="([^"]+)"', text):
            where, _, anchor = link.replace("/post-quantum-lab/", "", 1).partition("#") if link.startswith("/post-quantum-lab/") else link.partition("#")
            base = ROOT if link.startswith("/") else file.parent
            if re.match(r"[a-z]+:", link):
                if link.startswith("http:"):
                    bad.append(f"{file.relative_to(ROOT)}: not https: {link}")
                continue
            target = (base / where) if where else (ROOT if link.startswith("/") else file)
            target = target / "index.html" if target.is_dir() else target
            if not target.is_file():
                bad.append(f"{file.relative_to(ROOT)}: broken link {link}")
            elif anchor and target.suffix == ".html" and f'id="{anchor}"' not in target.read_text(encoding="utf-8"):
                bad.append(f"{file.relative_to(ROOT)}: no such place {link}")
    return bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--collect" in sys.argv:
        collect()
    projects = load()
    made = pages(projects)
    if "--check" not in sys.argv:
        for name, text in made.items():
            (ROOT / name).parent.mkdir(exist_ok=True)
            (ROOT / name).write_text(text, encoding="utf-8", newline="\n")
    wrong = problems(projects, made)
    print("\n".join(wrong) or f"{len(projects)} projects, {len(made)} pages, every link and number checked")
    sys.exit(bool(wrong))
