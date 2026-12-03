# -*- coding: utf-8 -*-
"""Check ONE lecture script without building the site (safe to run while other lectures are being written):
coverage of every slide once, images, deck PDF, every exercise check true, and every formula rendered by KaTeX.
Usage: python3 build/check_lecture.py Physics-2 L03"""
import json, os, re, subprocess, sys
os.environ["USTM_NOCACHE"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lecture_pages as lp
from lec_lib import fmt, _MATH

course, lid = sys.argv[1], sys.argv[2]
e = [x for x in lp.entries(course) if x[0] == lid]
assert e, "%s has no lecture %s in CATALOGUE" % (course, lid)
_, pages, first, deck, link = e[0]
mod = lp.load(lp.CATALOGUE[course][0], lid)
assert mod, "build/lectures/%s_%s.py not found" % (lp.CATALOGUE[course][0], lid)
done, todo = lp.check_lecture(course, lid, mod, pages, deck, first)
L = mod.LECTURE
assert L["id"] == lid and len(L["title"]) == 2 and len(L["intro"]) == 2 and L["chapter"] and L["books"], "LECTURE fields incomplete"
texts = list(L["title"]) + list(L["intro"])
for s in mod.SLIDES:
    texts += list(s["t"]) + [s["en"], s["vi"]] + (list(s["why"]) if s["why"] else [])
    for x in s["ex"]:
        texts += [x["q"], x["qv"], x["s"], x["sv"]] + (list(x["a"]) if isinstance(x["a"], tuple) else [x["a"]])
maths, bad = [], []
for t in texts:
    fmt(t)
    rest = _MATH.sub("", t)
    if "$" in rest: bad.append("unbalanced $ in: " + t[:100])
    if rest.count("**") % 2: bad.append("unpaired ** in: " + t[:100])
    maths += [(m.startswith("$$"), m.strip("$")) for m in _MATH.findall(t)]
    for m in _MATH.findall(t):                                       # KaTeX has no font for these Vietnamese letters: the browser logs a warning and falls back to another font
        odd = sorted({c for c in m if 0x1EA0 <= ord(c) <= 0x1EF9})
        if odd: bad.append("Vietnamese letters %s inside a formula have no KaTeX font: write the words outside $...$ or use an ASCII label (n_{\\text{w}}, \\text{red}): %s" % ("".join(odd), m[:80]))
katex = os.path.join(HERE, "..", "shared", "vendor", "katex", "katex.min.js")
js = ("const k=require(process.argv[1]);const a=JSON.parse(require('fs').readFileSync(0,'utf8'));let n=0;"
      "for(const [d,m] of a){try{k.renderToString(m,{displayMode:d,throwOnError:true,strict:'ignore'})}catch(e){n++;console.log('KaTeX: '+e.message.slice(0,160)+'  in  '+m.slice(0,120))}}process.exit(n?1:0)")
r = subprocess.run(["node", "-e", js, katex], input=json.dumps(maths), capture_output=True, text=True)
bad += [l for l in r.stdout.splitlines() if l]
UNITS = set("N C V J W T A m s kg cm mm nm km Hz MHz GHz kHz eV MeV keV rad K Pa F H Wb mT um mJ kV mA uC nC pC MV".split())
if course in ("Physics-1", "Physics-2"):                             # Physics: an answer with words must come in both languages
    for s in mod.SLIDES:
        for k, x in enumerate(s["ex"], 1):
            if isinstance(x["a"], str) and [w for w in re.findall(r"[A-Za-z]{2,}", _MATH.sub(" ", x["a"])) if w not in UNITS]:
                bad.append("slide %d exercise %d: the answer has words, give it as (English, Vietnamese): %s" % (s["n"], k, x["a"][:80]))
for b in bad: print("PROBLEM:", b)
nex = sum(len(s["ex"]) for s in mod.SLIDES)
print("%s %s: %d slides (%d-%d), %d formulas, %d exercises (%d checked by computer, %d conceptual), %d core slides, %d problems" % (
    course, lid, len(mod.SLIDES), first, first + pages - 1, len(maths), nex, done, todo, sum(s["v"] == 3 for s in mod.SLIDES), len(bad)))
sys.exit(1 if bad else 0)
