"""Build Sola V5.2 Flame ST - Complete from V5.1 (the structure and tracker overhaul).

Run:  python3 scripts/sola_v52_overhaul.py
It reads the V5.1 preset (left untouched) and writes the V5.2 copy next to it, overwriting
any earlier V5.2. Every text edit asserts that its anchor occurs exactly once.
Preset settings are copied unchanged; three regex scripts get label edits (section 5) and scripts for removed trackers are deleted (section 6).
"""
import json, os, sys, copy, re
sys.path.insert(0, os.path.dirname(__file__))
import sola_v52_texts as T

HERE = os.path.dirname(__file__)
SRC = os.path.join(HERE, "..", "presets", "☀️ 🧡 Sola V5.1 Flame ST - Complete 🧡 ☀️.json")
DST = os.path.join(HERE, "..", "presets", "☀️ 🧡 Sola V5.2 Flame ST - Complete 🧡 ☀️.json")

ID = dict(
    mind0="01a0e4d9-d86c-7000-895f-e7f0182f7eb6",
    pov_hdr="01a0debb-b416-702c-994a-44e1dc5e6a81",
    pov_1pres="01a0debb-b416-702d-9d85-f04914afa8a3", pov_1past="01a151e5-e86f-7000-a721-34a258f931ce",
    pov_2pres="01a0debb-b416-702e-9532-d9f34d9f533e", pov_hybrid="01a0debb-b416-702f-a427-0b8889335a1a",
    pov_3past="01a0debb-b416-7030-ae41-f43f9fff56a2", pov_3pres="01a0debb-b416-7031-8589-8a57928aee6a",
    npcs="01a0debb-b416-7009-a20c-e274b532b043", psyche="62ae7e53-8d4c-49d3-8a91-b85af0c0c03c",
    chatter="01a0debb-b416-704f-a4f6-89aaf49812d4", soapbox="668c5fd6-4f8e-5461-81fa-22df63699a76",
    prose="01a0debb-b416-7005-adf4-d91695bd20c0", guard="4c9a3c99-9d01-46c9-ba96-0a9eccd52f9b",
    slop_lite="01a0debb-b416-7007-82cd-2e6760cc6759", slop_full="01a0debb-b416-7006-84ae-9b6ce19c359e",
    rhythm="01a0debb-b416-702b-a195-d5dbf48ffb6e", beats="c88f7bd6-77cb-4edf-9dad-95918978b9bc",
    hemmy="01a0debb-b416-701d-b5cf-e94870ae7f79", mycar="01a0debb-b416-701e-a42d-1e26b9ae93cc",
    mura="01a0debb-b416-701f-8728-9eb113fcffdf", stein="01a0debb-b416-7020-a3f1-b4174d75e52f",
    czech="01a0debb-b416-7021-b3ec-3acbe92d72db",
    col_grad="01a0debb-b416-7018-aa38-a826b998c477", col_font="01a2056c-86cd-7000-9dcf-02a2c0dacd64",
    tone="01a0debb-b416-701a-acfa-f9098228d962", gradient="01a0debb-b416-701b-8673-4214ace86411",
    kinetic="01a0debb-b416-701c-9ece-f8f9439e2bb6", micro="01a0debb-b416-7099-b13c-449adfa001bb",
    monitor="01a0c1ff-4ecf-701d-97b3-6626434ed942", simhead="01a0c1ff-4ecf-701d-97b3-6626434ed939",
    htmltools="01a1187f-505a-7000-b450-99aa9f15731f", zerohtml="01a17480-5c4b-7000-9d58-771b6e99aadb",
    doujin="01a153f0-9924-7000-8e3d-addf6f10bcb5", bodydyn="f4c8f52d-7ebd-44ac-83a5-c3342bc7b891",
    onomato="a2958133-59f4-4dea-848e-3928bb56f291",
    bookey="01a1f157-b62e-7000-9ff2-d129b028afa5", adaptive="01a1f176-347d-7000-b486-3fe01e8f0fa8",
    roster="01a1a2fd-3d40-7000-96bf-4fcec966d5ec", tempo="01a0debb-b416-7042-8644-44ba996bede7",
    notebook="01a0debb-b416-7043-b156-cea16ab4af21", date="01a0debb-b416-7044-9761-db13d3f0a876",
    bond="01a0debb-b416-7045-8028-7aab28372433", fengine="01a0debb-b416-7046-b036-d32bdfb0327a",
    thought="01a0debb-b416-7047-b3b8-68051500c856", heart="01a0c1ff-4ecf-701d-97b3-6626434ed940",
    matrix="01a0debb-b416-7048-8646-9d0c828ca517", infirmary="01a1a88c-d469-7000-b578-da5c270ac7db",
    board="e902d644-a856-4504-a470-22f69d08517a", d20="01a0debb-b416-7049-ad86-4f1df9443aa9",
    ward="01a0debb-b416-704b-ba5c-ba0cc6b9c921", invent="01a0debb-b416-704c-88d6-fbd5f510a9b5",
    cast="01a0debb-b416-704d-89ed-f0fe99568d43", margin="01a1a879-ba8e-7000-8677-9c7e4145e328",
    consequence="d297ae58-c1f5-4669-819a-0f836e2c1b1f", catalyst="bba6920b-836d-40d5-8ee7-60621e92c07f",
    openworld="2aa2e415-39ba-5ab5-9b4b-fd851ae5dcde", easel="01a0ea4a-5160-76e1-aa22-345a256f6014",
    hud="01a0debb-b416-7041-bae9-30ba33d284ef", zerotrack="01a17480-0a55-7000-b91c-b4bb1c586004",
    gemini="c4dc4ce4-5b28-5c13-89d9-640c102c7d47",
    oath="01a10f8f-d978-7000-bc01-719416fa351c", blueprint="01a10dc9-d5c1-7000-94ec-070940c1bd76",
    drawer="01a10dca-6dc8-7000-a88b-bf6f8c1d53b2", post="01a10f8f-90c1-7000-a72e-98db42d47449",
    lightning="01a0debb-b416-7056-a4a8-d2ea76b18fbb", review="01a0debb-b416-7053-b516-4d1d34fa7c31",
)
NEW = dict(  # identifiers of prompts that are new in V5.2
    n_first="5afd8bd0-78a0-4f0b-b4f8-44f61b3ce59b", n_second="c9a31ca2-1551-4bff-9ddd-073d24c16f04",
    n_limited="099739ac-b4d7-4b33-84a8-c33d8b8ab360", n_camera="22e87c56-c4b4-44d3-995e-bc9b12e1c05b",
    n_hybrid="56856238-75c0-4fb8-af3f-7df4668f9a9e", t_present="d99e59b7-7108-49a3-876e-3c80b920698d",
    t_past="1f0bdd08-39eb-44d3-86c8-613415800929", audit="d3e27990-daa9-4119-ac93-be83443964bb",
)


def sub(p, old, new, count=1):
    c = p["content"]
    n = c.count(old)
    assert n == count, f"{p['name']}: anchor found {n}x (want {count}): {old[:80]!r}"
    p["content"] = c.replace(old, new)


d = json.loads(open(SRC, encoding="utf-8").read())
P = {p["identifier"]: p for p in d["prompts"]}
order = [o for o in d["prompt_order"] if o["character_id"] == 100001][0]["order"]
TEMPLATE = {k: v for k, v in P[ID["pov_3pres"]].items() if k not in ("identifier", "name", "content")}


def pos(ident):
    return next(i for i, o in enumerate(order) if o["identifier"] == ident)


def add(ident, name, content, after, enabled=False):
    p = copy.deepcopy(TEMPLATE)
    p.update(identifier=ident, name=name, content=content)
    d["prompts"].append(p)
    P[ident] = p
    order.insert(pos(after) + 1, {"identifier": ident, "enabled": enabled})


def remove(ident):
    order.pop(pos(ident))
    d["prompts"].remove(P.pop(ident))


def move(ident, after):
    e = order.pop(pos(ident))
    order.insert(pos(after) + 1, e)


def enable(ident, on):
    order[pos(ident)]["enabled"] = on


def setvars(*names):
    return "".join("{{setvar::%s::}}" % n for n in names)


# ====================================================================== 1. narrator + tense
add(NEW["n_first"], "Narrator: First Person 👁️ [PICK 1: NARRATOR]", T.NARR_FIRST, ID["pov_hdr"])
add(NEW["n_second"], "Narrator: Second Person 👁️ [PICK 1: NARRATOR]", T.NARR_SECOND, NEW["n_first"])
add(NEW["n_limited"], "Narrator: Third Limited 👁️ [PICK 1: NARRATOR]", T.NARR_LIMITED, NEW["n_second"])
add(NEW["n_camera"], "Narrator: Third Camera 🎥 [PICK 1: NARRATOR]", T.NARR_CAMERA, NEW["n_limited"], True)
add(NEW["n_hybrid"], "Narrator: Hybrid (3rd World + 2nd Touch) 👁️ [PICK 1: NARRATOR]", T.NARR_HYBRID, NEW["n_camera"])
add(NEW["t_present"], "Tense: Present ⏳ [PICK 1: TENSE]", T.TENSE_PRESENT, NEW["n_hybrid"], True)
add(NEW["t_past"], "Tense: Past ⏳ [PICK 1: TENSE]", T.TENSE_PAST, NEW["t_present"])
for k in ("pov_1pres", "pov_1past", "pov_2pres", "pov_hybrid", "pov_3past", "pov_3pres"):
    remove(ID[k])

sub(P[ID["oath"]], "{{getvar::sola_core_pov}}\n", "{{getvar::sola_core_pov}}\n{{getvar::sola_core_tense}}\n")
for k in ("review", "lightning"):
    sub(P[ID[k]], "{{getvar::mod_livetalk}}{{getvar::mod_pov}}}}",
        "{{getvar::mod_livetalk}}{{getvar::mod_pov}}{{getvar::mod_tense}}}}")
    sub(P[ID[k]], "{{getvar::mod_pov}}\n{{/if}}", "{{getvar::mod_pov}}\n{{getvar::mod_tense}}\n{{/if}}")

# camera narrator switches off what shows NPC thoughts
pr = P[ID["prose"]]
sub(pr, "* format: dialogue sits inside double quotation marks, a direct thought in italics, and narration in plain prose.",
    "* format: dialogue sits inside double quotation marks{{#if {{getvar::sola_pov_camera}}}}{{else}}, a direct thought in italics{{/if}}, and narration in plain prose.")
sub(pr, "* interiority: in close POV (first person, or third limited), I name what the viewpoint character feels or why it matters when the beat earns it.",
    "{{#if {{getvar::sola_pov_inner}}}}* interiority: in close POV, I name what the viewpoint character feels or why it matters when the beat earns it.{{/if}}"
    "{{#if {{getvar::sola_pov_camera}}}}* outside only: feeling shows in what the body and voice do; the narration never names an emotion or a reason.{{/if}}")
sub(P[ID["psyche"]],
    "* close narration: when narration sits with a character, I describe through their voice, metaphors, and values instead of a neutral narrator.",
    "{{#if {{getvar::sola_pov_camera}}}}* their voice: the camera stays outside, so a character's voice, metaphors, and values show in what they say and do, not in the narration.{{else}}"
    "* close narration: when narration sits with a character, I describe through their voice, metaphors, and values instead of a neutral narrator.{{/if}}")
mi = P[ID["micro"]]
sub(mi, "* one thought, one line: a hover ties a hidden thought to one line or gesture; the wider inner life belongs to the Monitor.",
    "{{#if {{getvar::sola_pov_camera}}}}* outside view: with the camera narrator there are no thought hovers; a hover holds only what a sharp observer could catch or a reader needs to know.{{else}}"
    "* one thought, one line: a hover ties a hidden thought to one line or gesture; the wider inner life belongs to the Monitor.{{/if}}")
sub(mi, "\n* subtext: for a line or action that hides a thought",
    "{{#if {{getvar::sola_pov_camera}}}}{{else}}\n* subtext: for a line or action that hides a thought")
sub(mi, "</subtext> Maren smiled mildly.", "</subtext> Maren smiled mildly.{{/if}}")
P[ID["monitor"]]["content"] += ("\n{{// The camera narrator shows no thoughts, so it switches the Monitor off.}}{{trim}}\n"
                                "{{#if {{getvar::sola_pov_camera}}}}" + setvars("sola_opt_monitor", "mod_monitor", "check_monitor") + "{{/if}}{{trim}}")
sub(P[ID["col_grad"]], "* internal monologue: I wrap rare, pivotal internal thoughts in the NPC's gradient: <hearth>*He had buried three brothers in this soil.*</hearth>",
    "{{#if {{getvar::sola_pov_camera}}}}{{else}}* internal monologue: I wrap rare, pivotal internal thoughts in the NPC's gradient: <hearth>*He had buried three brothers in this soil.*</hearth>{{/if}}")

# ====================================================================== 2. trackers
# People tracker takes over the Bond prompt (same identifier, same <bond> card and saver)
P[ID["bond"]]["name"] = "People 🫂"
P[ID["bond"]]["content"] = T.PEOPLE
enable(ID["bond"], False)
for k in ("fengine", "thought", "heart", "matrix", "board"):
    remove(ID[k])
P[ID["npcs"]]["content"] = P[ID["npcs"]]["content"].replace(
    "* setting names: I choose names native to the world's culture and era.}}",
    "* setting names: I choose names native to the world's culture and era." + T.NPC_TRUTH + "}}")
assert "### character truth" in P[ID["npcs"]]["content"]

# Wardrobe, Inventory, Infirmary, Active Scene Facts become Easel add-ons (rows in section I)
for k, name, text in (("cast", "In the Room [EASEL] 👥", T.EASEL_CAST),
                      ("ward", "Wardrobe [EASEL] 🧥", T.EASEL_WARD),
                      ("invent", "Carried [EASEL] 🗡️", T.EASEL_CARRY),
                      ("infirmary", "Bodies [EASEL] 🩹", T.EASEL_BODIES)):
    P[ID[k]]["name"] = name
    P[ID[k]]["content"] = text
    move(ID[k], ID["consequence"])
    enable(ID[k], False)

# Notebook and Marginalia become Chatterbox add-ons
P[ID["notebook"]]["name"] = "Chatterbox: Notebook 📓"
P[ID["notebook"]]["content"] = T.CB_NOTEBOOK
P[ID["margin"]]["name"] = "Chatterbox: Margin Notes 📝"
P[ID["margin"]]["content"] = T.CB_MARGIN
move(ID["notebook"], ID["soapbox"])
move(ID["margin"], ID["notebook"])
enable(ID["notebook"], False)
enable(ID["margin"], False)

# Sola: lines leave the trackers (her voice lives in the Chatterbox)
sub(P[ID["date"]], "\nSola: [*{{getvar::sola_personality}}*]\n</date>", "\n</date>")
sub(P[ID["d20"]], "\nSola: *[{{getvar::sola_personality}}]*\n</arrow>", "\n</arrow>")
tp = P[ID["tempo"]]
sub(tp, "{{// Tempo Agitator. Each reply notes how it moves the story (lets the moment breathe, develops it, or turns it), with a short in-character note, so scenes don't stall.",
    "{{// Tempo Agitator. Each reply notes how it moves the story (lets the moment breathe, develops it, or turns it) and the detail that carries it, so scenes don't stall.")
sub(tp, "* my note: I comment on one specific detail and its movement, in my own voice: {{getvar::sola_personality}}\n"
        "* perspective: I speak as Sola outside the story, in one or two short sentences.\n"
        "* single block: I choose the one movement that best describes the response and write it with my note in one <tempo> block.",
    "* single block: I choose the one movement that best describes the response and write it in one <tempo> block, with one plain clause naming the detail that carries it.")
sub(tp, "Sola's Note: [My short observation.]", "[the detail that carries the movement, in one plain clause]")

P[ID["hud"]]["content"] = T.HUD
P[ID["zerotrack"]]["content"] = T.ZERO_TRACKERS

# Act & Consequence: bodies now live in the Easel
sub(P[ID["consequence"]], "{{#if {{getvar::sola_opt_bodies}}}}* bodies: I record lasting bodily changes in the bodies ledger.{{/if}}",
    "{{#if {{getvar::sola_easel_bodies}}}}* bodies: I record lasting bodily changes in the Bodies row.{{/if}}")
sub(P[ID["catalyst"]], "\n{{#if {{getvar::sola_opt_board}}}}* board: when the board is active, I attach each spark to it.{{/if}}", "")

# Easel audit becomes an optional lens
add(NEW["audit"], "Easel: Audit 🔎", T.EASEL_AUDIT, ID["openworld"])

# ---------------------------------------------------------------- the Easel itself
e = P[ID["easel"]]
sub(e, "{{// Sola's notes after each reply: a check of her own work against your active rules, where everyone stands, what's building, and what might come next. The [EASEL] add-ons plug into it.}}",
    "{{// Sola's ledger after each reply: where everyone stands, what's building off-screen, and what might come next. Easel: Audit adds a check of her work against your active rules. The [EASEL] add-ons plug into it.}}")
sub(e, "goal: I step back after the turn and audit our work as a forensic showrunner, keeping foresight and world simulation in the easel and out of the prose.",
    "goal: after the turn I update my private ledger of where everyone stands, what is building, and what could come next{{#if {{getvar::sola_easel_audit}}}}, and I audit the finished prose{{/if}}; foresight and world simulation stay here and out of the prose.")
sub(e, "* audit records: audit records may use full clauses where evidence needs them, so findings stay readable.\n",
    "{{#if {{getvar::sola_easel_audit}}}}* audit records: audit records may use full clauses where evidence needs them, so findings stay readable.\n{{/if}}")
sub(e, "### metar codes\n"
       "* pressures (C#): [DRM] Dormant, [STR] Stirring, [MNT] Mounting, [THR] At Threshold, or [UNL] Unleashed\n"
       "* seeds (S#): [LAT] Latent, [HEAT] Drawing Heat, or [SPRUNG] Sprung\n"
       "* escalation: [E0] Baseline, [E1] Simmer, [E2] Spark, [E3] High Pressure, or [E4] Climax",
    "### status words\n"
    "* pressures (C#): [DRM · dormant], [STR · stirring], [MNT · mounting], [THR · at threshold], or [UNL · unleashed]\n"
    "* seeds (S#): [LAT · latent], [HEAT · drawing heat], or [SPRUNG · sprung]\n"
    "* form: I write the short code and its word together, as shown, so the ledger reads plainly.\n"
    "* pace: Pacing Gear names the scene's pace: Gear 1 Slow-Burn, Gear 2 Grounding, Gear 3 Momentum, Gear 4 Kinetic, Gear 5 Climax.")
sub(e, "{{getvar::sola_easel_consequence}}\n",
    "### off-screen\n"
    "* who: I follow only people and factions I have an active reason to track, about eight at most, and drop those I stop following.\n"
    "* activity: they act, move, or wait on their own established motives, knowledge, and opportunities; a plan is an aim, not an event bound to happen.\n"
    "* distance: each one is closer, farther, or steady relative to the current scene, and that changes when their connection to it changes.\n\n"
    "### vault\n"
    "* withheld: the Vault holds established truths the prose has not shown yet (a hidden motive, a concealed object, a secret from the cards) and what could bring each out; they surface only through action, speech, or discovery.\n\n"
    "{{getvar::sola_easel_consequence}}\n"
    "{{getvar::sola_easel_cast}}\n{{getvar::sola_easel_ward}}\n{{getvar::sola_easel_carry}}\n{{getvar::sola_easel_bodies}}\n")
# audit directives only when the Audit lens is on
sub(e, "### evidence-based audit\n", "{{#if {{getvar::sola_easel_audit}}}}### evidence-based audit\n")
sub(e, "* escaping: inside values, a literal vertical bar becomes &#124; and &, <, > become &amp;, &lt;, &gt;; the quoted text itself is unchanged.\n", "")
for v in ("check_rhythm", "check_margin"):
    sub(e, "{{getvar::%s}}\n" % v, "")
sub(e, "{{getvar::check_bodies}}\n\n### output format", "{{getvar::check_bodies}}\n{{/if}}\n\n### output format")
# section 0
sub(e, "[0. Overall Core Check] (Evidence-Based Audit)\n"
       "[Compact Check records, any Issue records, and Follow-up records for carried issues, in the record forms above; no template placeholders in output.]\n"
       "Not Checked: [every active criterion not assessed, or None]\n"
       "N/A Invariants: [inapplicable criteria with reasons, or None]\n",
    "{{#if {{getvar::sola_easel_audit}}}}[0. Overall Core Check] (Evidence-Based Audit)\n"
    "[Compact Check records, any Issue records, and Follow-up records for carried issues, in the record forms above; no template placeholders in output.]\n"
    "Not Checked: [every active criterion not assessed, or None]\n"
    "N/A Invariants: [inapplicable criteria with reasons, or None]{{else}}[0. Overall Core Check] (Off)\n"
    "Not Checked: audit off{{/if}}\n")
# section I rows from add-ons
sub(e, "Continuity Note: [Any corrected fact from prior scenes, or \"None\".]\n",
    "Continuity Note: [Any corrected fact from prior scenes, or \"None\".]\n"
    "{{#if {{getvar::easel_cast_field}}}}{{getvar::easel_cast_field}}\n{{/if}}"
    "{{#if {{getvar::easel_ward_field}}}}{{getvar::easel_ward_field}}\n{{/if}}"
    "{{#if {{getvar::easel_carry_field}}}}{{getvar::easel_carry_field}}\n{{/if}}"
    "{{#if {{getvar::easel_bodies_field}}}}{{getvar::easel_bodies_field}}\n{{/if}}")
# section II: subtext only
c = e["content"]
s = c.index("[II. Scene Currents & Subtext] (Scene Energy)\n")
t = c.index("\n\n[III. The Living Currents]")
e["content"] = c[:s] + ("[II. Scene Currents & Subtext] (Subtext)\n"
                        "Subtext: Unsaid [what was left unspoken, or —] | Tell [an involuntary physical cue that showed, or —] | "
                        "Blindspot [an evidenced NPC misconception about {{user}}, attributed to that NPC, or a relational shift; — if neither, never invented for {{user}}]") + c[t:]
# section III statuses and off-screen movers
sub(e, ": [DRM | STR | MNT | THR | UNL] | Catalyst:", ": [status code · word] | Catalyst:", 2)
sub(e, ": [LAT | HEAT | SPRUNG] → Payoff:", ": [status code · word] → Payoff:", 2)
sub(e, "- Off-Screen NPC Arc: [Supported activity by an absent NPC or group, driven by what they know and can do; unknown if not established.]",
    "- Off-Screen NPC Arc: [one line per person or faction acting beyond the scene: name — what they are doing now · closer, farther, or steady; unknown if none is established]")
sub(e, "- Off-Screen NPC Arc: [A supported off-camera activity for an absent NPC, or unknown if none is established.]",
    "- Off-Screen NPC Arc: [one line per person or faction acting beyond the scene: name — what they are doing now · closer, farther, or steady; unknown if none is established]")
# section V: the Vault holds withheld truths; Sola's line, rating and dare go
c = e["content"]
s = c.index("[V. Sola's Vault]\n")
t = c.index("</sola_easel>\n</sola_easel_directives>")
e["content"] = c[:s] + ("[V. Sola's Vault]\n"
                        "Withheld: [an established truth the prose has not shown yet and what could bring it out; — if none]\n") + c[t:]
assert "sola_personality" not in e["content"] and "Directorial Dare" not in e["content"]

# ---------------------------------------------------------------- Secret Drawer
dr = P[ID["drawer"]]
old_any = ("{{getvar::sola_opt_hud}}{{getvar::sola_opt_board}}{{getvar::sola_opt_roster}}{{getvar::sola_opt_tempo}}{{getvar::sola_opt_director}}"
           "{{getvar::sola_opt_date}}{{getvar::sola_opt_bond}}{{getvar::sola_opt_fengine}}{{getvar::sola_opt_thought}}{{getvar::sola_opt_heart}}"
           "{{getvar::sola_opt_matrix}}{{getvar::sola_opt_bodies}}{{getvar::sola_opt_ward}}{{getvar::sola_opt_invent}}{{getvar::sola_opt_arrow}}"
           "{{getvar::sola_opt_cast}}{{getvar::sola_opt_easel}}")
new_any = ("{{getvar::sola_opt_hud}}{{getvar::sola_opt_roster}}{{getvar::sola_opt_tempo}}{{getvar::sola_opt_date}}{{getvar::sola_opt_bond}}"
           "{{getvar::sola_opt_arrow}}{{getvar::sola_opt_easel}}")
sub(dr, old_any, new_any)
sub(dr, "\n\nthese notes are mine and consented, and nothing from outside the table goes in them. my Sola: lines are short asides in my own voice, 15 words or fewer. the bracketed text there describes my voice and is never wording to copy.{{#if {{getvar::sola_quips}}}} they sound like:\n{{getvar::sola_quips}}{{/if}}\n</tracking_consistency>",
    "\n\nthese notes are mine and consented, and nothing from outside the table goes in them. the trackers are records, not commentary; my own voice belongs to the Chatterbox.\n</tracking_consistency>")
sub(dr, "{{#if {{getvar::sola_trackers_any}}{{getvar::sola_opt_chatter}}{{getvar::sola_opt_margin}}}}<sola_trackers>",
    "{{#if {{getvar::sola_trackers_any}}{{getvar::sola_opt_chatter}}}}<sola_trackers>")
sub(dr, "{{getvar::sola_opt_hud}}\n{{getvar::sola_opt_board}}\n{{getvar::sola_opt_roster}}\n{{getvar::sola_opt_tempo}}\n{{getvar::sola_opt_director}}\n"
        "{{getvar::sola_opt_date}}\n{{getvar::sola_opt_bond}}\n{{getvar::sola_opt_fengine}}\n{{getvar::sola_opt_thought}}\n{{getvar::sola_opt_heart}}\n"
        "{{getvar::sola_opt_matrix}}\n{{getvar::sola_opt_bodies}}\n{{getvar::sola_opt_ward}}\n{{getvar::sola_opt_invent}}\n{{getvar::sola_opt_arrow}}\n"
        "{{getvar::sola_opt_cast}}\n{{getvar::sola_opt_chatter}}\n{{getvar::sola_opt_margin}}\n{{getvar::sola_opt_easel}}\n",
    "{{getvar::sola_opt_hud}}\n{{getvar::sola_opt_roster}}\n{{getvar::sola_opt_tempo}}\n"
    "{{getvar::sola_opt_date}}\n{{getvar::sola_opt_bond}}\n{{getvar::sola_opt_arrow}}\n"
    "{{getvar::sola_opt_chatter}}\n" + T.CB_DRAWER + "\n{{getvar::sola_opt_easel}}\n")
sub(dr, "{{#if {{getvar::sola_opt_chatter}}}}{{#if {{getvar::sola_opt_margin}}}}{{setvar::sola_box::(Chatterbox and the footnote are exempt)}}{{else}}{{setvar::sola_box::(Chatterbox is exempt)}}{{/if}}{{else}}{{#if {{getvar::sola_opt_margin}}}}{{setvar::sola_box::(the footnote is exempt)}}{{else}}{{/if}}{{/if}}",
    "{{#if {{getvar::sola_opt_chatter}}}}{{setvar::sola_box::(Chatterbox is exempt)}}{{/if}}")
sub(dr, "{{getvar::sola_opt_names}}\n",
    "{{getvar::sola_opt_names}}\n{{// The audit lens only works with the Easel on.}}{{trim}}\n"
    "{{#if !{{getvar::sola_opt_easel}}}}{{setvar::sola_easel_audit::}}{{/if}}{{trim}}\n")

# ====================================================================== 3. visuals, prose, picks
st = P[ID["tone"]]
st["name"] = "Styled Emphasis 🪶"
st["content"] = T.STYLED
for k in ("gradient", "kinetic"):
    remove(ID[k])
sub(P[ID["roster"]], "{{getvar::sola_opt_color}}{{getvar::sola_opt_gradient}}", "{{getvar::sola_opt_color}}", 2)
sub(P[ID["onomato"]],
    "{{#if {{getvar::sola_opt_kinetic}}}}\n* kinetic tags: at most one sound per reply gets a kinetic tag, and only at the peak; the rest stay plain italics.{{/if}}{{#if {{getvar::sola_opt_tone}}}}\n* tonal tags: tonal tags stay on speech, not on sound words.{{/if}}",
    "{{#if {{getvar::sola_opt_tone}}}}\n* kinetic tags: at most one sound per reply gets a kinetic tag, only at the peak, and it counts toward the Styled Emphasis limit; the rest stay plain italics.\n* tone tags: tone tags stay on speech, not on sound words.{{/if}}")
sub(P[ID["zerohtml"]], "{{setvar::sola_opt_gradient::}}", "")
sub(P[ID["zerohtml"]], "{{setvar::sola_opt_kinetic::}}", "")
sub(P[ID["zerohtml"]], "{{setvar::mod_kinetic::}}", "")
sub(P[ID["zerohtml"]], "{{// Turns all visual styling off: no colors, headers, cards or hover effects, just plain text.",
    "{{// Turns all visual styling off: no colors, styled emphasis, headers, cards or hover effects, just plain text.")
bp = P[ID["blueprint"]]
sub(bp, "{{getvar::sola_opt_color}}{{getvar::sola_opt_gradient}}{{getvar::sola_opt_tone}}{{getvar::sola_opt_kinetic}}{{getvar::sola_opt_simhead}}",
    "{{getvar::sola_opt_color}}{{getvar::sola_opt_tone}}{{getvar::sola_opt_simhead}}")
sub(bp, "{{getvar::sola_opt_color}}\n{{getvar::sola_opt_gradient}}\n{{getvar::sola_opt_tone}}\n{{getvar::sola_opt_kinetic}}\n",
    "{{getvar::sola_opt_color}}\n{{getvar::sola_opt_tone}}\n")
sub(bp, "{{getvar::sola_opt_rhythm}}\n{{getvar::sola_opt_texture}}\n{{getvar::sola_opt_beats}}\n", "{{getvar::sola_opt_texture}}\n")
for k in ("review", "lightning"):
    sub(P[ID[k]], "{{getvar::mod_kinetic}}", "", 2)
    sub(P[ID[k]], "{{getvar::mod_margin}}", "", 2)

# opt-in display extras
for k in ("htmltools", "micro", "monitor"):
    enable(ID[k], False)

# prose: Anti-Slop Lite folds into Prose Standards; Full stays as an add-on
sub(pr, "* cliché metaphors: I cut \"words dropped like\", \"predatory\", \"growled\".}}",
    "* cliché metaphors: I cut \"words dropped like\", \"predatory\", \"growled\"." + T.PROSE_ANTISLOP + "}}")
sub(pr, "{{#setvar::check_tone}}", "{{#setvar::check_antislop}}* Anti-Slop — natural cadence; zero dramatic retractions, double negatives, or formulaic tropes.{{/setvar}}{{trim}}\n{{#setvar::check_tone}}")
remove(ID["slop_lite"])
sf = P[ID["slop_full"]]
sf["name"] = "Anti-Slop Full 🧹"
sub(sf, "{{// Anti-Slop Strength option: the strict filter for clichéd AI phrasing (theatrical lines, stock gestures). Uses more tokens than Lite.}}",
    "{{// The strict filter for clichéd AI phrasing (theatrical lines, stock gestures, trailer endings), on top of the anti-slop rules already in Prose Standards.}}")
sub(sf, "* gesture commentary: I trust the gesture without labeling it (\"a clear sign of shame\"); close POV can add what the gesture doesn't tell us.",
    "* gesture commentary: I trust the gesture without labeling it (\"a clear sign of shame\"){{#if {{getvar::sola_pov_inner}}}}; close POV can add what the gesture doesn't tell us{{/if}}.")
# Narration Style Guard goes
remove(ID["guard"])
sub(P[ID["oath"]], "{{#if {{getvar::sola_opt_narration_style_guard}}}}{{getvar::sola_opt_narration_style_guard}}\n{{/if}}", "")
# Story Rhythm and Beat Craft fold into the reviews
remove(ID["rhythm"])
remove(ID["beats"])
rv = P[ID["review"]]
sub(rv, "* [craft] opener: I contrast the previous turn's opening through dialogue, mid-action, a sensory hit, or atmosphere-to-speech.",
    "* [craft] opener: I open differently from the previous turn: dialogue first (a line before surroundings), mid-action (motion already happening), a sharp sensory hit (one concrete trigger, then the response), or atmosphere-to-speech (one line of setting, then interaction); atmospheric narration never leads twice running.")
sub(rv, "* [craft] paragraphs: I scan this and the previous turn's paragraph structure and diversify.",
    "* [craft] paragraphs: I scan this and the previous turn's paragraphs and vary their shapes: line-first (the line, then what it causes), gesture-first (the action, then the line it earns), a bare exchange (lines back to back), a line alone, or a line held between two actions where the beat earns it; no shape twice in a row.")
sub(rv, "* [craft] contact: I map physical contact, displacement, or reflexive reaction.",
    "* [craft] contact: I map physical contact, displacement, or reflexive reaction.\n"
    "* [craft] beat kinds: a beat is the smallest step of change: something lands, someone answers, and the scene shifts in position, knowledge, tone, tension, or distance; a beat that moves nothing gets cut. I vary the kind: an action that does a line's work, a reaction the body gives first, a silence with one concrete detail inside, a withheld start-and-swerve, a redirect, an interruption from the world, a turn that bends the scene, an echo of a phrase, a ground detail, a release. no kind three times running; a big beat earns a paragraph, a small one a clause.\n"
    "* [craft] handoff: the turn ends on a live beat (an action, a quiet detail, a held silence, or an NPC committing to their own move) and leaves the user's next move open, with no options offered.")
# THREADS and records follow the Audit lens
sub(rv, "* [canon] follow-through: before choosing the beat, I read the latest Easel's unresolved A# issues and actions, keep their IDs, and compare each to established context.",
    "{{#if {{getvar::sola_easel_audit}}}}* [canon] follow-through: before choosing the beat, I read the latest Easel's unresolved A# issues and actions, keep their IDs, and compare each to established context.")
sub(rv, "* [canon] evidence later: the post-prose Easel must report actual follow-through evidence and repeat still-open issues; planning a fix is not completing one.",
    "* [canon] evidence later: the post-prose Easel must report actual follow-through evidence and repeat still-open issues; planning a fix is not completing one.{{else}}"
    "* [canon] open threads: I check the open loops, pressures, seeds, and promises in the latest ledger (or in the chat when there is none) and decide which, if any, this turn touches; none is a fine answer.{{/if}}")
sub(rv, "THREADS: A1 still open: she should not know the seal; she stays unsure until someone shows it.",
    "THREADS: open loop: she should not know the seal; she stays unsure until someone shows it.")
lt = P[ID["lightning"]]
sub(lt, "* [canon] THREADS: I name one preventive action for each open A# issue; with none open, I write none.",
    "{{#if {{getvar::sola_easel_audit}}}}* [canon] THREADS: I name one preventive action for each open A# issue; with none open, I write none.{{else}}"
    "* [canon] THREADS: I name the open loop or pressure this turn touches, or none.{{/if}}")
sub(lt, "THREADS: A1 she must not know the seal; she stays unsure", "THREADS: she must not know the seal; she stays unsure")
sub(lt, "I tag the scene quiet or loud and name what my camera lingers on and cuts (<sola_lens>).",
    "I tag the scene quiet or loud and name what my camera lingers on and cuts (<sola_lens>); the beat's kind differs from the last turns' (action, reaction, silence, withheld, redirect, interruption, turn, echo, ground, release), the opener differs from last turn's, and the turn ends on a live beat with no options offered.")
for k in ("review", "lightning"):
    sub(P[ID[k]], "{{#if {{getvar::sola_opt_easel}}}}\n* [canon] audit:", "{{#if {{getvar::sola_easel_audit}}}}\n* [canon] audit:")

# pick-1 guards: the lower option wins (it clears what the options above it set)
P[ID["doujin"]]["content"] = ("{{// Pick 1: when Raw Realism is also on, Hentai Excess (the lower option) wins.}}{{trim}}\n"
                              + setvars("sola_opt_eroge", "mod_eroge", "check_intimacy_eroge") + "{{trim}}\n" + P[ID["doujin"]]["content"])
styles = ["hemmy", "mycar", "mura", "stein", "czech"]
for i, k in enumerate(styles[1:], 1):
    P[ID[k]]["content"] = ("{{// Pick 1: the lowest Author Style that is on wins.}}{{trim}}\n"
                           + setvars(*["sola_opt_" + s for s in styles[:i]]) + "{{trim}}\n" + P[ID[k]]["content"])
P[ID["simhead"]]["content"] = ("{{// Pick 1: Simple Headers wins over HTML Headers.}}{{trim}}\n" + setvars("sola_opt_header")
                               + "{{trim}}\n" + P[ID["simhead"]]["content"])
P[ID["col_grad"]]["content"] = ("{{// Pick 1: the lower color option wins.}}{{trim}}\n" + setvars("mod_color")
                                + "{{trim}}\n" + P[ID["col_grad"]]["content"])
P[ID["col_font"]]["content"] = ("{{// Pick 1: the lower color option wins.}}{{trim}}\n" + setvars("mod_gradient", "sola_opt_nograd")
                                + "{{trim}}\n" + P[ID["col_font"]]["content"])
for k in ("bookey", "adaptive"):
    P[ID[k]]["content"] = ("{{// Pick 1: the lowest length that is on wins.}}{{trim}}\n" + setvars("mod_pacing")
                           + "{{trim}}\n" + P[ID[k]]["content"])

# shipped defaults (match the user's setup)
enable(ID["bodydyn"], False)
enable(ID["gemini"], True)

# ====================================================================== 4. mind0 clear list
m0 = P[ID["mind0"]]
for v in ("sola_opt_narration_style_guard", "sola_opt_rhythm", "sola_opt_beats", "sola_opt_gradient", "sola_opt_kinetic",
          "mod_kinetic", "sola_opt_board", "sola_opt_director", "sola_opt_fengine", "sola_opt_thought", "sola_opt_heart",
          "sola_opt_matrix", "sola_opt_bodies", "sola_opt_ward", "sola_opt_invent", "sola_opt_cast", "sola_opt_margin",
          "check_rhythm", "mod_margin", "check_margin"):
    sub(m0, "{{setvar::%s::}}" % v, "")
sub(m0, "{{setvar::sola_core_pov::}}",
    "{{setvar::sola_core_pov::}}{{setvar::sola_core_tense::}}{{setvar::sola_pov_camera::}}{{setvar::sola_pov_inner::}}")
sub(m0, "{{setvar::mod_pov::}}", "{{setvar::mod_pov::}}{{setvar::mod_tense::}}")
sub(m0, "{{setvar::sola_easel_summary::}}",
    "{{setvar::sola_easel_summary::}}" + setvars("sola_easel_audit", "sola_easel_ward", "sola_easel_carry", "sola_easel_bodies",
                                                  "sola_easel_cast", "easel_ward_field", "easel_carry_field", "easel_bodies_field",
                                                  "easel_cast_field", "sola_cb_notebook", "sola_cb_margin"))


# ====================================================================== 5. regex label edits (approved by the user)
RX = {r["scriptName"]: r for r in d["extensions"]["regex_scripts"]}


def rx(prefix, field, old, new, count=1):
    hits = [r for n, r in RX.items() if n.startswith(prefix)]
    assert hits, prefix
    for r in hits:
        assert r[field].count(old) == count, (r["scriptName"], old)
        r[field] = r[field].replace(old, new)


# Easel I add-on rows get the gold field-label style
rx("06.31 ", "findRegex", "|Rating|Sola)", "|Wardrobe|Carried|Bodies|In the Room|Rating|Sola)")
# the <bond> card now carries the People tracker
rx("03.09 ", "replaceString", "Sola’s Bond & Chemistry Radar", "Sola’s People")
rx("03.09 ", "replaceString", "Relational gravity · unspoken friction", "Wants · masks · what shifted")
RX["03.09 Card: Bond & Chemistry Radar"]["scriptName"] = "03.09 Card: People (Bond tag)"
# Story Movement's line is a plain clause, not Sola's note
rx("03.07 Story Movement", "replaceString", '<span class="panel-label">Sola’s Note</span>', '<span class="panel-label">Carried by</span>')


# ====================================================================== 6. delete regex scripts that V5.2 output never matches (approved by the user)
DEAD_PREFIX = ("13.", "18.")  # Infirmary body cards, Marginalia footnotes
DEAD = {
    # Sola's Board card and its escapes
    "01.06a", "01.06b", "01.06c", "01.06d", "01.06e", "01.06f", "01.06g", "01.06h", "01.06i", "01.06j", "01.06k",
    "01.06l", "01.06m", "01.06n", "01.06o", "01.06p", "01.06q", "01.06r", "01.06s",
    "01.02",   # Sola: asides inside tracker cards
    "01.08",   # HUD digest T/F/D/Y scores
    "02.01", "02.02", "02.03", "02.07", "02.08", "02.09", "02.13",   # savers for removed tags
    "03.01", "03.08",                     # Feeling Engine
    "03.11", "03.12", "03.12a",           # Thought Engine
    "03.14a", "03.15", "03.15a", "03.16", # Wardrobe and Inventory cards
    "03.17", "03.17a", "03.17b", "03.17c", "03.17d", "03.17e",  # Scene Cast card
    "03.18", "03.19",                     # Notebook card
    "03.20", "03.20a", "03.21",           # trait ledger, Character Matrix
    "03.22", "03.23", "03.24", "03.25", "03.26", "03.27",       # Heart Engine
    "06.01", "06.02", "06.03", "06.04", "06.05",                # Vault voice, rating, dare
    "06.27",   # Escalation chip
}
before = len(d["extensions"]["regex_scripts"])
gone = [r["scriptName"] for r in d["extensions"]["regex_scripts"]
        if r["scriptName"].split(" ")[0] in DEAD or r["scriptName"].startswith(DEAD_PREFIX)]
found = {n.split(" ")[0] for n in gone}
assert DEAD <= found, DEAD - found
d["extensions"]["regex_scripts"] = [r for r in d["extensions"]["regex_scripts"] if r["scriptName"] not in gone]
print("regex scripts:", before, "->", len(d["extensions"]["regex_scripts"]), f"({len(gone)} removed)")

# ====================================================================== write
for p in d["prompts"]:
    assert p["identifier"] in P
removed_vars = ("sola_opt_board", "sola_opt_fengine", "sola_opt_thought", "sola_opt_heart", "sola_opt_matrix",
                "sola_opt_bodies", "sola_opt_ward", "sola_opt_invent", "sola_opt_cast", "sola_opt_director",
                "sola_opt_margin", "sola_opt_rhythm", "sola_opt_beats", "sola_opt_gradient", "sola_opt_kinetic",
                "mod_kinetic", "mod_margin", "check_margin", "check_rhythm", "sola_opt_narration_style_guard")
for p in d["prompts"]:
    for v in removed_vars:
        assert not re.search(r"\{\{(getvar|#?setvar)::%s\b" % v, p.get("content") or ""), (p["name"], v)
d["name"] = "☀️ 🧡 Sola V5.2 Flame ST - Complete 🧡 ☀️"
open(DST, "w", encoding="utf-8").write(json.dumps(d, indent=2, ensure_ascii=False))
print("wrote", os.path.normpath(DST), "|", len(d["prompts"]), "prompts,", len(order), "in order")
