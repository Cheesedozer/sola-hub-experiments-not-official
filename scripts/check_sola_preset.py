"""Sanity checks for a Sola preset: JSON validity, prompt_order integrity,
getvar-after-setvar ordering, balanced {{#if}}/{{/if}} and braces, and unread variables."""
import json, re, sys
f = sys.argv[1]
d = json.load(open(f, encoding="utf-8"))          # 1. valid JSON
P = {p["identifier"]: p for p in d["prompts"]}
order = [o for o in d["prompt_order"] if o["character_id"] == 100001][0]["order"]
ok = True
missing = [o["identifier"] for o in order if o["identifier"] not in P]   # 2. order entries exist
print("prompt_order entries missing from prompts:", missing or "none"); ok &= not missing
dup = {o["identifier"] for o in order if [x["identifier"] for x in order].count(o["identifier"]) > 1}
print("duplicate prompt_order entries:", dup or "none"); ok &= not dup
sets, gets = {}, {}
for i, o in enumerate(order):
    c = P[o["identifier"]].get("content") or ""
    for v in set(re.findall(r"\{\{#?setvar::([A-Za-z0-9_]+)(?:::|\}\})", c)): sets.setdefault(v, []).append(i)
    for v in set(re.findall(r"\{\{getvar::([A-Za-z0-9_]+)\}\}", c)): gets.setdefault(v, []).append(i)
    if c.count("{{#if") != c.count("{{/if}}"):
        print("UNBALANCED #if in", P[o["identifier"]]["name"]); ok = False
    if c.count("{{") != c.count("}}"):
        print("UNBALANCED braces in", P[o["identifier"]]["name"], c.count("{{"), c.count("}}")); ok = False
bad = [(v, g[0], sets.get(v)) for v, g in gets.items() if v not in sets or min(sets[v]) > min(g)]
print("getvar without an earlier setvar:", bad or "none"); ok &= not bad          # 3.
print("set but never read:", sorted(v for v in sets if v not in gets) or "none")
print("ALL CHECKS PASSED" if ok else "CHECKS FAILED")
