# Sola V5.2 Flame ST: structure and tracker overhaul

V5.2 is a new file: `presets/☀️ 🧡 Sola V5.2 Flame ST - Complete 🧡 ☀️.json`. V5.1 is unchanged and remains the fallback.

The build is reproducible: `python3 scripts/sola_v52_overhaul.py` reads V5.1 and writes V5.2. The new texts are in `scripts/sola_v52_texts.py`. Every edit is made by prompt identifier and checks that its anchor text appears exactly once.

## What the audit found

- **Too much tracking.** V5.1 had eleven trackers on by default. Five of them recorded the same thing: what NPCs feel and think. Those five were Feeling Engine, Thought Engine, Heart Engine, Character Matrix and Bond, and Story Review's PEOPLE field and the Monitor covered the same ground again. Every reply had to write all of them before or after the prose.
- **No real camera narrator.** "Third-Person Present" was a limited POV that allowed NPC thoughts. The Monitor, Thought Engine, Heart Engine, thought hovers, italic thoughts and "internal monologue" gradients also put thoughts on the page. That contradicts camera-style narration.
- **Several Sola voices.** Sola commented in seven trackers' `Sola:` lines and in Story Movement's note. She also commented in the Easel's Vault, the Notebook, Marginalia, the Chatterbox and the Soapbox.
- **Three visual systems on one sentence.** Tonal Typography, Emphasis Gradients and Kinetic each had their own frequency rule, so they added up.
- **Duplicated prose rules.** Story Rhythm repeated Story Review SHAPE, and Beat Craft repeated BEAT. Anti-Slop Lite overlapped Prose Standards.
- **Pick-1 groups weren't enforced.** With two options on, both were sent in some groups.

## Changes

### 1. Narrator and Tense replace the six POV prompts

| New prompt | What it does |
|---|---|
| Narrator: First Person | the viewpoint NPC is "I"; thoughts allowed for that head |
| Narrator: Second Person | "you" for {{user}}; senses only |
| Narrator: Third Limited | one head at a time; may share that NPC's thoughts |
| **Narrator: Third Camera** (default) | outside every head: no thoughts, no named feelings, no inner voice |
| Narrator: Hybrid | third person world, second person touch |
| **Tense: Present** (default) / Tense: Past | the tense lines, combined with any narrator |

**Third Camera switches off everything that shows NPC thoughts:**

- **Sola's Monitor:** removed, together with its review and audit lines.
- **Interactive Mechanics:** loses the `subtext` thought hover. A hover may hold only what a sharp observer could catch.
- **Prose Standards:** drops "a direct thought in italics" and the close-POV interiority line, and adds "feeling shows in what the body and voice do".
- **Living Psyche:** "close narration through their voice" becomes "their voice shows in what they say and do".
- **Styled Emphasis and Gradient ALL The Time:** the italic-thought gradient example is dropped.
- **Anti-Slop Full:** "close POV can add what the gesture doesn't tell us" applies only to First Person or Third Limited.

### 2. Trackers

| Before | After |
|---|---|
| Feeling Engine, Thought Engine, Heart Engine, Character Matrix, Bond & Chemistry | **People 🫂** (off by default). For each pair it records Dynamic, a +/− Shift with its cause, Motives (including one want that isn't about {{user}}) and Mask (what they show and what they hold back). No scores. It reuses the `<bond>` card, its display and its saver. |
| Character Matrix's orientation, own-errand, no-mirroring and active-flaw rules | moved into **Authentic NPCs** (required, always on) as "character truth" |
| Sola's Board (chess) | Easel III "Off-Screen NPC Arc": one plain line per mover (what they are doing; closer, farther or steady), with the Board's rules in an "off-screen" block |
| Wardrobe, Carried Inventory, Infirmary, Active Scene Facts | **[EASEL] add-ons** (off by default) that add one row each to Easel section I: Wardrobe, Carried, Bodies, In the Room |
| Sola's Notebook, Sola's Marginalia | **Chatterbox add-ons**: a 📓 notebook text and a ✎ margin-note text |
| Easel V: Sola line, dare rating, dare | the 🎯 dare is now an occasional Chatterbox text; V holds **Withheld** (an established truth the prose hasn't shown yet, and what could bring it out) |
| `Sola:` lines in Time Tracker, D20, Wardrobe, Inventory, Cast and Bond; Story Movement's note | removed. The tracker rules now say "the trackers are records, not commentary". Story Movement keeps one plain clause, and the Mind's quips moved into the Chatterbox's voice. |
| Master HUD digest with T/F/D/Y scores | `Day · time · place · MOVEMENT` |

### 3. Easel

- **Section 0 (Audit)** is a separate toggle, **Easel: Audit 🔎**, off by default. With it off, the model writes only `0. Overall Core Check (Off)` and `Not Checked: audit off`; the whole audit rulebook and every module's `check_*` criterion stay out of the prompt. Story Review THREADS and the Lightning THREADS line now follow the same switch: issue IDs when Audit is on, open loops otherwise.
- **Section II** keeps only Subtext. Climate, Escalation (E0–E4) and Scene Initiative are gone.
- **Status codes** are written as code plus word, for example `[MNT · mounting]` and `[LAT · latent]`. Pacing Gear keeps its names (`Gear 2: Grounding`). The escaping rule (`&#124;` and so on) is gone.
- **The Easel is purely factual**: no Sola voice line.

### 4. Visuals

- **Styled Emphasis 🪶** replaces NPC Tonal Typography, Emphasis Gradients and Kinetic Tonal Emphasis. It has the same tags (so the same display regexes apply) and **one shared limit: at most three styled spans per reply**. A line in its speaker's normal color doesn't count.
- **Off by default (opt-in):** Sola HTML Tools (object cards), Interactive Mechanics (hovers) and Sola's Monitor.

### 5. Prose

- **Anti-Slop Lite** is now a section of Prose Standards, which is always on. Anti-Slop Full stays as an add-on on top of it.
- **Story Rhythm** is folded into Story Review SHAPE: the four opener types, the five paragraph shapes and "no shape twice in a row".
- **Beat Craft** is folded into Story Review BEAT: beat anatomy, ten beat kinds, "no kind three times running" and the live-beat handoff. Lightning BEAT gets a one-line version.
- **Narration Style Guard** is removed.

### 6. Pick-1 guards (the lower option wins)

A lower option now clears what the options above it set:

- Hentai Excess clears Raw Realism.
- Each Author Style clears the styles above it.
- Simple Headers clears HTML Headers.
- Gradient ALL The Time and HTML Font Tags clear the color options above them.
- Bookey-quo and Adaptive clear the pacing line left by a higher length option.
- Narrator and Tense set all of their own variables, so the lowest pick wins.

### 7. Shipped defaults

| Setting | Default |
|---|---|
| Mind | Riot |
| Narrator and tense | Third Camera, Present |
| Explicit modules | all off, including Body Dynamics |
| Easel | on; Audit off; Act & Consequence on |
| Chatterbox | on |
| Gemini patch | on |
| Styled Emphasis | on |
| People | off |

## What stops, what replaces it, does it matter

| Removed or merged | What the model stops doing | What replaces it | Matters for your writing? |
|---|---|---|---|
| Feeling Engine | scoring each NPC's mood 0–4 on five scales every turn | People's Dynamic/Shift (off by default); Story Review PEOPLE (want, mask, voice) | No. The numbers never reached the prose. Removing them frees attention and output length. |
| Thought Engine | a five-question interview with the lead NPC every turn, including "what would you blurt out" | People's Motives/Mask; the Vault's Withheld | No. Under a camera narrator it also tempted thought-leaks. |
| Heart Engine | Ego/Nerve/Body/Psyche notes per NPC | nothing direct; Story Review PEOPLE and Body Dynamics (when explicit) cover the parts that show | No |
| Character Matrix | a location/orientation/traits/voice/mask block per turn | its rules now sit in Authentic NPCs, which is always on, so they reach the model even with every tracker off | Slightly positive: the orientation and anti-mirror rules no longer depend on a tracker being enabled |
| Bond & Chemistry | the pair/dynamic/shift card on by default | People (off by default; same card) | Only if you want the relationship card. Turn People on. |
| Sola's Board | a 64-square chess layout with piece types and colors | one plain off-screen line per mover in Easel III | No. The square, piece and color bookkeeping was effort without prose value. You lose the chessboard graphic. |
| Wardrobe / Inventory / Infirmary / Scene Facts cards | separate cards outside the Easel | one Easel row each (opt-in), same rules in short form | Continuity is the same. The separate cards and their graphics (the Infirmary's body diagram) no longer appear. Rows need the Easel on. |
| Notebook, Marginalia | separate end-of-reply blocks | occasional Chatterbox texts (opt-in) | No. Same content, one channel. |
| Easel dare and rating | the dare in the Easel | occasional 🎯 Chatterbox text; Sola says next time whether she took it | No |
| `Sola:` lines in trackers | 7–12 one-line asides every reply | the Chatterbox | No. Fewer interruptions. |
| Audit (section 0) by default | quoting evidence against 4 core and 2+ craft criteria every reply | the Audit toggle, off | It only measured the prose after it was written. Turn it on if you want the report. |
| Easel II Climate, Escalation, Initiative | naming a "climate" and an E-level | Subtext stays; Pacing Gear covers pace | No |
| Tonal + Gradients + Kinetic as three modules | up to about seven styled spans a reply (1–2 gradients plus 1–3 kinetic plus any tone) | Styled Emphasis: three at most, total | Positive: less visual noise, and the styling marks the moments that matter |
| Story Rhythm, Beat Craft | the same lists read as standing rules in the system prompt | the same lists in Story Review, read while planning each turn | Neutral to positive. With review off entirely, these lists aren't sent. |
| Anti-Slop Lite | — (all seven rules kept) | Prose Standards § anti-slop | No change |
| Narration Style Guard | one line: keep the card's mood, tell it in Sola's style | the Oath, the lens and the card-primacy rule already say this | No |
| Monitor, thought hovers, italic thoughts (camera only) | putting NPC thoughts on the page | outward-only narration | Yes, intended: this is your camera style |

## Regex: what it touches and what changed

You approved three label edits. They are applied by section 5 of the build script, and no other regex script differs from V5.1.

| Script | Edit |
|---|---|
| 06.31 Easel: Native Field Labels | adds Wardrobe, Carried, Bodies and In the Room to the gold field-label list |
| 03.09 Card (renamed "03.09 Card: People (Bond tag)") | the title "Sola's Bond & Chemistry Radar" becomes "Sola's People"; the subtitle becomes "Wants · masks · what shifted" |
| 03.07 Story Movement (Sustain, Develop, Turn) | the panel label "Sola's Note" becomes "Carried by" |

To keep the displays working without further regex edits:

- **Easel tag and the six headers are unchanged.** The Director's Chart (06.29) only draws when all six section headers 0, I, II, III, IV and V are present, so section 0 stays (as "Off") and V stays (holding Withheld).
- **Status chips (06.11–06.14, 06.23–06.26)** still match, because the codes stay in front of the word: `[MNT · mounting]`.
- **The Pacing Gear chip (06.28)** still matches `Gear 2: Grounding`.
- **People uses the `<bond>` tag.** The card, the pair slip (03.01a), the +/− shift chips, the field labels (99.00 knows Motives and Mask) and the saver (02.05, which strips old cards from history after 5 messages) all apply.
- **Styled Emphasis** keeps every tag name, so the 07, 08 and 09 display scripts apply as before.
- **The Chatterbox** extras are ordinary `<sola_text>` bubbles (14.02).

I checked this by running the display regexes on a sample V5.2 reply in a browser. The chart, chips, the gold Easel row labels, the People card, the Story Movement card and the Chatterbox all render.

### Deleted: scripts that matched nothing

You approved deleting the 166 scripts whose tags V5.2 never produces. Section 6 of the build script removes them. The regex scripts go from 492 to 326, and the file from 1.59 MB to 1.12 MB.

| Removed | Scripts |
|---|---|
| Infirmary body cards | 13.* |
| Marginalia footnotes | 18.* |
| Sola's Board | 01.06a–s |
| tracker `Sola:` asides | 01.02 |
| T/F/D/Y digest chips | 01.08 |
| Feeling, Thought, Heart, Matrix, Notebook, Wardrobe, Inventory and Scene Cast cards | 03.01, 03.08, 03.11–03.12a, 03.14a–03.27 |
| Savers for removed tags | 02.01–02.03, 02.07–02.09, 02.13 |
| Vault voice, rating and dare | 06.01–06.05 |
| Escalation chip | 06.27 |

Kept:
- everything that still matches V5.2 output, including the audit renderers for when Easel: Audit is on;
- scripts that were already disabled in V5.1.

The display of a sample V5.2 reply is byte-for-byte the same before and after the deletion.

**Old chats:** a chat started on V5.1 still holds the old tracker blocks (`<fengine>`, `<sola_board>` and so on). Under V5.2 those old messages show the raw text, and those blocks are no longer trimmed from history. Use V5.1 for old chats, or start new chats on V5.2.

## Not done: the bucket restructure (Q10)

The plan was to let modules append to shared buckets with `{{addvar}}`, so adding a module wouldn't need edits in five assembly prompts. That depends on how SillyTavern's `addvar` treats text (it adds numbers and appends strings, and a value that looks like a number would be added rather than appended). I can't run SillyTavern here to test it. Rewiring every module on an untested assumption could silently drop modules, so V5.2 keeps the current wiring. It is cleaner now: fewer variables, and no dead ones (the checker lists only the old `sola_patch`).

## Checks

- **JSON:** valid. 170 prompts, 168 in the order, no missing or duplicate order entries.
- **getvar/setvar:** every `getvar` has a `setvar` earlier in the order. Set but never read: `sola_patch` (as in V5.1).
- **Unchanged from V5.1:** the preset settings, and every regex script except the three label edits above.
- **Size:** I simulated the macros, with the same setup sent to both versions.

  | Setup | V5.1 | V5.2 |
  |---|---|---|
  | Defaults | ≈133k characters | ≈87k characters |
  | Your setup | ≈149k characters | ≈97k characters |

  That's about 12–13k tokens less per request. The bigger saving is on the output side: each reply no longer writes Feeling, Thought, Heart, Matrix, Bond, Board, the audit or seven `Sola:` lines.

## Watch for

- **Thoughts on the page.** With Third Camera, check that the first replies show no italic thoughts or "she wonders" lines. If they slip in, the narrator's rules are what to strengthen.
- **The Easel chart.** If a model drops a section header, the Easel falls back to the plain card. Nothing breaks, but the folding chart won't draw.
- **People.** Turn it on if you miss the relationship card. It is off by default because Story Review already plans want and mask every turn.

## Tested in SillyTavern 1.19.1

I ran a real SillyTavern 1.19.1 in the sandbox. A local stand-in server played the model: it recorded each request and replied with a fixed sample. I imported V5.2, allowed its regex scripts, and chatted with a test character.

- **Prompt assembly:** SillyTavern's own macro engine built the prompt (about 71k characters), with no leftover `{{...}}` macros. Everything the design calls for was present:
  - the camera narrator and present tense;
  - no italic-thought rule;
  - no Monitor, no People, no thought hovers;
  - Easel section 0 "Off" and the Withheld field in V;
  - the Chatterbox's occasional texts, including the dare;
  - THREADS in its open-loops form;
  - Prose Standards' anti-slop section;
  - "character truth" in Authentic NPCs;
  - the Gemini patch.
- **Display:** the HUD, the six-section Easel chart (status and gear chips, gold labels for Wardrobe, Bodies and Withheld), the People card (Motives and Mask labels), the Story Movement card ("Carried by") and the Chatterbox bubbles all rendered. No raw tags were left.
- **History:** after 8 turns, older replies reached the model as prose only. The savers strip the HUD, Easel, People, Story Movement and Chatterbox blocks once they're old enough.
- **Fixed during testing:** the preset's internal name still said V5.1. It now says V5.2.

Not tested: real model writing quality. That needs your Gemini key and a real chat.
