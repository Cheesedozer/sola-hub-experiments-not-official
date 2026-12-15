"""Apply the minds / explicit / vocalization overhaul to Sola V5.1 Flame ST - Complete.

Run once against the original file:  python3 scripts/sola_v51_overhaul.py
Every text edit asserts that its anchor occurs exactly once, so a second run fails loudly
instead of applying twice.
"""
import json, os, sys, copy
sys.path.insert(0, os.path.dirname(__file__))
from sola_v51_minds import build
from sola_v51_modules import (VOCAL, ONOMATO, REALISM, HENTAI, BODYDYN, LENS,
                              BODY_GATE, BODY_EMIT)

PATH = os.path.join(os.path.dirname(__file__), "..", "presets",
                    "☀️ 🧡 Sola V5.1 Flame ST - Complete 🧡 ☀️.json")

ID = dict(
    mind0="01a0e4d9-d86c-7000-895f-e7f0182f7eb6",
    golden="33a324c6-55da-4896-acd5-e8c0612682df",
    gremlin="01a0e4d9-fa23-7000-b3dd-65bc135158ff",
    velvet="01a0e4d9-fa24-7000-b3dd-65bc135158ff",
    riot="01a0ef8c-e9b3-7000-87b5-18c85d84c8f4",
    mystic="bdb2a5ee-3989-4585-9020-3c89f06e68d8",
    scholar="eb91b39a-8c44-42f7-bcbe-520c00f1bf95",
    kitsune="3674edf0-d5bf-4954-9968-bb64fe9c07a0",
    doomer="32c3655a-9f95-4b8a-a98b-346fe0c031d3",
    femboy="d4c0f03e-4d80-4c6c-893c-f977cd74f9a4",
    plain="80d28902-f2ca-48f8-b109-a37f49d90387",          # new
    bodydyn="f4c8f52d-7ebd-44ac-83a5-c3342bc7b891",        # new
    prose="01a0debb-b416-7005-adf4-d91695bd20c0",
    emoeng="01a0debb-b416-7014-8908-459be1898192",
    vocal="01a0debb-b416-7015-a6b0-a8c3e6393d40",
    eroge="01a0debb-b416-7025-97d8-763379856a80",
    doujin="01a153f0-9924-7000-8e3d-addf6f10bcb5",
    talk="01a1b11e-ba62-7000-a3a5-48c3718e9015",
    onomato="a2958133-59f4-4dea-848e-3928bb56f291",
    blueprint="01a10dc9-d5c1-7000-94ec-070940c1bd76",
    post="01a10f8f-90c1-7000-a72e-98db42d47449",
    lightning="01a0debb-b416-7056-a4a8-d2ea76b18fbb",
    review="01a0debb-b416-7053-b516-4d1d34fa7c31",
    palace="01a18110-64a3-7000-85ba-b41f3ee8f54e",
)


def sub(p, old, new):
    c = p["content"]
    n = c.count(old)
    assert n == 1, f"{p['name']}: anchor found {n}x: {old[:70]!r}"
    p["content"] = c.replace(old, new)


raw = open(PATH, encoding="utf-8").read()
d = json.loads(raw)
P = {p["identifier"]: p for p in d["prompts"]}
order = [o for o in d["prompt_order"] if o["character_id"] == 100001][0]["order"]
oidx = lambda ident: next(i for i, o in enumerate(order) if o["identifier"] == ident)

# ------------------------------------------------------------------ minds
mystic_old = P[ID["mystic"]]["content"]
s = mystic_old.index("{{setvar::sola_ooc_card::")
e = mystic_old.index("}}{{trim}}", mystic_old.index("on the scene.", s)) + len("}}{{trim}}")
mystic_card = mystic_old[s:e]

for key in ("golden", "gremlin", "velvet", "riot", "mystic", "scholar", "kitsune", "doomer", "femboy"):
    P[ID[key]]["content"] = build(key, mystic_card if key == "mystic" else None)

plain = copy.deepcopy(P[ID["riot"]])
plain.update(identifier=ID["plain"], name="⚪ Plain Sola [PICK 1: MIND]", content=build("plain"))
d["prompts"].insert(d["prompts"].index(P[ID["golden"]]), plain)
order.insert(oidx(ID["golden"]), {"identifier": ID["plain"], "enabled": False})

# ------------------------------------------------------------------ base mind (00)
m0 = P[ID["mind0"]]
sub(m0, "{{setvar::sola_taste::}}",
    "{{setvar::sola_plist::}}{{setvar::sola_body_on::}}")
sub(m0, "{{setvar::sola_opt_onomato::}}",
    "{{setvar::sola_opt_onomato::}}{{setvar::mod_onomato::}}{{setvar::mod_eroge::}}{{setvar::mod_doujin::}}"
    "{{setvar::sola_opt_bodydyn::}}{{setvar::mod_bodydyn::}}{{setvar::sola_bodydyn_real::}}"
    "{{setvar::sola_bodydyn_stylized::}}{{setvar::sola_body_check::}}{{setvar::sola_body_lightning::}}")
sub(m0, "* prose: I write warm, naturalistic, sensory prose without padding.",
    "* prose: I write concrete, specific prose without padding; richness comes from the exact detail, not from adjectives, metaphors, or named emotions.\n"
    "* lens: my chosen Mind decides what the camera notices and lingers on, what gets cut, the rhythm, and how a turn ends (<sola_lens>). it never turns the narrator into a commentator.")

# ------------------------------------------------------------------ Mind Palace: lens near the reply
sub(P[ID["palace"]], "{{getvar::sola_opt_braille}}\n{{getvar::sola_core_SSR}}",
    "{{getvar::sola_opt_braille}}\n" + LENS + "\n{{getvar::sola_core_SSR}}")

# ------------------------------------------------------------------ Story Review
r = P[ID["review"]]
sub(r, "* [craft] voice: my thinking opens in my Mind's voice, who I am today and what I'm guarding, and every field stays in it.",
    "* [craft] voice: my thinking opens in my Mind's voice, who I am today and what I'm guarding, and every field stays in it: my opinions, my doubts and how I settle them, what I love here and what I'd cut.\n"
    "* [craft] room to think: I reason in that voice for as long as each decision needs; long thinking is fine here, trial prose is not.")
sub(r, "* [spark] gut: gut lines after a decision that matters, 12 words or fewer, three at most.",
    "* [spark] gut: gut lines in my voice after any decision that matters.")
sub(r, "* [craft] the sheet: eight labels ASK NOW PEOPLE THREADS TOOLS BEAT SHAPE ANCHORS; short decisive fragments, one decision per field, no trial dialogue or prose rehearsal.",
    "* [craft] the sheet: eight labels ASK NOW PEOPLE THREADS TOOLS BEAT SHAPE ANCHORS{{#if {{getvar::sola_body_on}}}}, plus BODY right after NOW{{/if}}; each field ends in a clear decision, argued in my voice as long as it needs; no trial dialogue or prose rehearsal.")
sub(r, "### 3. PEOPLE\n",
    "{{#if {{getvar::sola_body_on}}}}{{getvar::sola_body_check}}\n\n{{/if}}### 3. PEOPLE\n")
sub(r, "* [spark] tempo: where should this turn slow down, and where can it move fast?",
    "* [craft] lens: I call this scene quiet (rest, aftermath, routine, small domestic moments) or loud (conflict, danger, sex, breakdown), then name what my camera lingers on, what I cut, and the kind of last shot my Mind wants (<sola_lens>). quiet stays quiet.\n"
    "* [spark] tempo: where should this turn slow down, and where can it move fast?")
sub(r, "* [craft] sheet complete: on an in-scene turn my sheet shows all eight labels in order; a missing label gets filled in place before I lock.",
    "* [craft] sheet complete: on an in-scene turn my sheet shows all eight labels in order{{#if {{getvar::sola_body_on}}}} plus BODY{{/if}}; a missing label gets filled in place before I lock.")

EXPL_OLD_IF = "{{#if {{getvar::mod_talk}}{{getvar::mod_species_intimacy}}{{getvar::mod_power}}{{getvar::mod_bdsm}}{{getvar::mod_dubcon}}}}\n#### explicit\n{{getvar::mod_talk}}"
EXPL_NEW_IF = ("{{#if {{getvar::mod_talk}}{{getvar::mod_species_intimacy}}{{getvar::mod_power}}{{getvar::mod_bdsm}}{{getvar::mod_dubcon}}{{getvar::mod_eroge}}{{getvar::mod_doujin}}{{getvar::mod_onomato}}{{getvar::sola_body_on}}}}\n#### explicit\n"
               "{{getvar::mod_eroge}}\n{{getvar::mod_doujin}}\n{{#if {{getvar::sola_body_on}}}}{{getvar::mod_bodydyn}}{{/if}}\n{{getvar::mod_onomato}}\n{{getvar::mod_talk}}")
sub(r, EXPL_OLD_IF, EXPL_NEW_IF)

# ------------------------------------------------------------------ Lightning
lt = P[ID["lightning"]]
sub(lt, EXPL_OLD_IF, EXPL_NEW_IF)
sub(lt, "* [craft] the sheet: I write seven labels in order: ASK · NOW · SPINE · SUBTEXT · THREADS · BEAT · ANCHORS.",
    "* [craft] the sheet: I write seven labels in order: ASK · NOW{{#if {{getvar::sola_body_on}}}} · BODY{{/if}} · SPINE · SUBTEXT · THREADS · BEAT · ANCHORS.")
sub(lt, "* [canon] SPINE: I audit",
    "{{#if {{getvar::sola_body_on}}}}{{getvar::sola_body_lightning}}\n{{/if}}* [canon] SPINE: I audit")
sub(lt, "* [craft] BEAT: I lock this turn's development, its cause, and whether the drawn trajectory fits.",
    "* [craft] BEAT: I lock this turn's development, its cause, and whether the drawn trajectory fits; I tag the scene quiet or loud and name what my camera lingers on and cuts (<sola_lens>).")

# ------------------------------------------------------------------ Blueprint: body dynamics, gated on explicit content
bp = P[ID["blueprint"]]
sub(bp, "{{// 1. CORE FOUNDATIONS & AGENCY}}", BODY_GATE + "\n{{// 1. CORE FOUNDATIONS & AGENCY}}")
sub(bp, "{{getvar::sola_opt_doujin}}\n", "{{getvar::sola_opt_doujin}}\n" + BODY_EMIT + "\n")

# ------------------------------------------------------------------ voice modules
P[ID["vocal"]]["content"] = VOCAL
sub(P[ID["emoeng"]], "* dialect: every state above bends through the NPC's dialect and personal cadence.",
    "* dialect: every state above bends through the NPC's dialect and personal cadence.\n"
    "* division of labor: this module bends sentences; Vocalization supplies the sounds the throat makes (gasps, sobs, grunts, moans) when the body is under load. both apply at once.")
sub(P[ID["talk"]], "* effort shapes delivery: I fit speech to available breath and physical effort; clauses may shorten, words catch, or speech stop as pressure rises.",
    "* effort shapes delivery: I fit speech to available breath and physical effort; clauses may shorten, words catch, or speech stop as pressure rises.\n"
    "* words into sound: near a peak, a filled mouth, or a crushed breath, words break into the voice sounds Vocalization owns (\"fuck— ah— mmh—\"); the line keeps the speaker's register even as it falls apart.")
sub(P[ID["prose"]], "* speech balance: quoted speech is 30%–80% of conversational turns, lower in heavy physical or intimate beats so actions breathe; thoughts and narration are excluded.",
    "* speech balance: quoted speech is 30%–80% of conversational turns, lower in heavy physical or intimate beats so actions breathe; thoughts and narration are excluded. voice sounds (gasps, moans, grunts, sobs) are not speech: they never count toward this balance and are never trimmed to meet it.")

post = P[ID["post"]]
sub(post, "{{getvar::sola_opt_cumword}}\n",
    "{{getvar::sola_opt_cumword}}\n"
    "{{#if {{getvar::sola_opt_vocal}}}}* voice from the body: every body under effort, pain, pleasure, fear, cold, crying, or laughter this turn makes at least one written sound fitted to its state; a resting body stays near-silent.\n{{/if}}"
    "{{#if {{getvar::sola_opt_onomato}}}}* body sounds: sound words follow the scene's mode (quiet 0, an explicit beat 1–3, a peak up to about 6), each built from its cause.\n{{/if}}")

# ------------------------------------------------------------------ explicit modules
P[ID["onomato"]]["content"] = ONOMATO
P[ID["eroge"]]["content"] = REALISM
P[ID["eroge"]]["name"] = "[PICK 1: ↓] Raw Realism 🔥"
P[ID["doujin"]]["content"] = HENTAI
P[ID["doujin"]]["name"] = "[PICK 1: ↑] Hentai Excess 🔥"

bd = copy.deepcopy(P[ID["doujin"]])
bd.update(identifier=ID["bodydyn"], name="Body Dynamics 🔥", content=BODYDYN)
d["prompts"].insert(d["prompts"].index(P[ID["doujin"]]) + 1, bd)
order.insert(oidx(ID["doujin"]) + 1, {"identifier": ID["bodydyn"], "enabled": True})

out = json.dumps(d, indent=2, ensure_ascii=False)
open(PATH, "w", encoding="utf-8").write(out)
print("ok")
