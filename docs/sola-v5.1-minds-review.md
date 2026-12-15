# Sola V5.1 Flame ST – Complete: minds, explicit, and vocalization review

This covers only `presets/☀️ 🧡 Sola V5.1 Flame ST - Complete 🧡 ☀️.json`. The Lite, base ST, Lumi and Tavo files are unchanged.

The edits are applied by `scripts/sola_v51_overhaul.py`. The new texts live in `scripts/sola_v51_minds.py` and `scripts/sola_v51_modules.py`, and `scripts/check_sola_preset.py` runs the validity checks.

**Important limit:** I can't run Gemini from here. The diagnosis below comes from reading the preset and its history. The tests are design checks I ran on the text, by reading it and with a word-overlap script. The samples are hand-written, to show what each mind is *built* to produce. Real chats are the final test, and section 7 lists what to watch for.

---

## 1. Diagnosis

### Why Riot faded

| Cause | Evidence in V5.1 |
|---|---|
| Riot was told to stay out of the prose | Riot's own text ended: *"The prose is the sound. I'm not in it. I'm in the booth."* |
| A neutral voice sat over every mind | The always-on base mind said *"I write warm, naturalistic, sensory prose"*. It loaded before Riot and set the same voice for every mind. |
| The persona loaded early and only once | `sola_heart` was read only by ⚜️ Oath, which sits above the character card and the whole chat history. Nothing about the mind's voice came near the latest message. |
| Riot's best text never reached the model | `sola_ooc` (the richest Riot text) is read only by Directors OOC, which is **off**. `sola_taste` was read by **nothing**. `sola_personality` (one line) only reaches the trackers and the chat modules. |
| Planning was capped | Story Review limited the mind voice to "short decisive fragments" and gut lines of "12 words or fewer, three at most". |
| Nothing said how a mind shapes narration | No field described what the camera notices, cuts, or ends on, so with no instruction the model fell back to the warm neutral base. |

Git history agrees with this. V5 and V5.1 have the same Riot text, so Riot wasn't damaged by a later edit; it was built to stay out of the prose. The V5 Refined branch tried a fix, but it still said *"Keep Riot's voice out of prose,"* the same problem.

### Why vocalization was rare

| Cause | Evidence |
|---|---|
| Permission, not a trigger | The only planning line was *"I integrate ... non-verbal vocal texture **where earned**"*. Nothing said *when* a sound is owed. |
| The module was only an example list | Four lines of sample sounds, with no link to body states. |
| Prose Standards suppressed it | *"quoted speech ... lower in heavy physical or intimate beats"*. Gasps written in quotes count as speech, so this told the model to write fewer of them exactly when they're needed. |
| Explicit styles didn't plan sound | Eroge, Doujin and Onomatopoeia had no planning line, so nothing in Story Review asked "what does this body sound like?" |
| Body sounds were off | Onomatopoeia is off by default. |

These turned out *not* to be causes:
- The Gemini patch says nothing about sound.
- Occam's Razor only covers casual dialogue wording.
- Anti-Slop Lite has no rule against sounds.
- The banned-word list (which includes "breath hitching") is off by default.

---

## 2. Where everything lands now

| Text | Stored in | Read by | Position |
|---|---|---|---|
| Mind identity + Ali:Chat illustrations | `sola_heart` | ⚜️ Oath | top of the prompt (permanent, like a card description) |
| Mind **lens** (PList) + how it reaches the prose | `sola_plist` | 🕯️ Mind Palace, new `<sola_lens>` block | after the chat history, right before planning: this is Trappu's "PList near the latest message" |
| Planning voice | `sola_think` | Story Review | end of prompt |
| OOC voice | `sola_ooc` | Directors OOC (when on) | as before |
| Tracker asides | `sola_quips` | Secret Drawer | as before |
| One-line voice | `sola_personality` | Chatterbox, Soapbox, trackers, Easel, Directors OOC | as before |
| Sign-off / truth line / name | `sola_signoff`, `sola_law`, `sola_msg` | Post-History, Reasoning header, OOC wrappers | as before |

I adapted Trappu's method for co-authors. The Ali:Chat examples demonstrate *both* the mind's talking voice and its camera, using short narration excerpts. I did that because, as Trappu says, *you get out what you put in*: the old examples were all OOC chatter, so they only taught the model how to chat. The PList is ordered minor to major, ending on the camera, the entry that matters most.

---

## 3. Every change in plain language

### Minds
- **All nine minds were rebuilt.** Each now has:
  - a short identity paragraph;
  - 4–5 Ali:Chat illustrations (a quiet scene, a loud scene, what it refuses, its contradiction, explicit scenes), each with a narration excerpt in that mind's style;
  - a PList lens covering beauty, voice, refuses, contradiction, explicit lens, loud mode, quiet mode, rhythm, cuts, endings and camera;
  - new planning and OOC examples.
- Every set of illustrations uses different situations and names, and is labeled as an illustration never to be copied.
- **⚪ Plain Sola is new**, at the top of the mind list and off by default. It has no persona, but it fills every field other modules read, so OOC, Chatterbox, trackers, Story Review and the sign-off all keep working.
- **Base Sola Mind** no longer says "warm, naturalistic". It now says: *concrete, specific prose; richness from exact detail, not adjectives, metaphors or named emotions; the chosen Mind decides camera, cuts, rhythm and endings.*
- **The new `<sola_lens>` block** in the Mind Palace (shown with every mind) does three things:
  - It says the narration never speaks *as Sola*, with no commentary and no asides, and that the mind's slang stays in thinking, OOC and trackers.
  - It has the model decide **quiet or loud first**. Quiet mode adds no friction, stakes or sound effects.
  - It says the lens works *inside* the active style modules.
- **Story Review**:
  - The mind voice now runs through every field, "as long as each decision needs", and the gut-line limits are gone.
  - SHAPE gained a **lens** line: call the scene quiet or loud, then name what the camera lingers on, what gets cut, and the last shot.
- **Lightning Story Review** stays brief. BEAT now also tags quiet or loud and names the lens.
- `sola_taste` was removed. Nothing read it. "Beauty" in the PList replaces it, and changes what the camera treats as worth lingering on.

### Explicit & Kink
- **Doujin Excess → Hentai Excess** (same toggle, renamed and rewritten):
  - one or two signature excesses per scene;
  - a visible effect (bulge, throat, belly);
  - loud from first contact to climax, with quiet build-up and aftermath;
  - one X-ray cutaway per scene at most, at the peak, framed as a camera shot;
  - physical changes persist until resolved, and pain stays optional;
  - manga shorthand (steam, sweat, trembling, hearts in the eyes) stated as fact;
  - ♡ allowed on voice sounds at the peak.
- **Eroge Mode → Raw Realism** (same toggle, renamed and rewritten): real limits, so acts strain, need adjusting, or don't work. Pain from a real limit gets a response. Aftermath is soreness and tenderness.
- **Body Dynamics 🔥 is new**, on by default, and sends nothing unless an explicit module is on. It covers:
  - comparing sizes, not labeling them ("very large" becomes "past her navel");
  - fixing positions and angles first;
  - entry, path, depth and the stop point;
  - where a bulge shows on the outside;
  - weight and force;
  - what the jaw, throat and breath can do;
  - limits;
  - changes that carry forward.

  It adds a realism or stylized paragraph, depending on whether Hentai Excess is on. It also adds a **BODY** field to Story Review (and a BODY line to Lightning).
- **Onomatopoeia was rewritten** from your draft:
  - The sound is built from its cause, and a real word comes before an invented one.
  - The letters follow the physics. This is presented as a map, not a word bank, and "glide", "gulch" and the duplicate "schlp" are gone.
  - The wetness arc and size or depth both change the word.
  - Rhythm patterns cover single, sustained, accelerating, slowing and still.
  - **Counts**: 0 in quiet moments, 1–3 in an ordinary beat, about 6 at a peak.
  - **Placement**: inline italics, with one peak sound per reply allowed on its own line.
  - Kinetic tags go on at most one sound per reply.
  - Voices belong to Vocalization.
- Raw Realism, Hentai Excess, Onomatopoeia and Body Dynamics now each add a line to the planning step's **explicit** tool list. Before, none of them did.

### Vocalization
- **Rewritten around triggers**:
  - effort;
  - pain;
  - pleasure;
  - strain and fullness, linked to Body Dynamics;
  - breath (running, fear, crying, cold, drink);
  - laughter and relief;
  - release.

  It also sets rules on spelling sounds out phonetically, matching the sound to the person (the proud bite it down), placement, escalation, variety, and keeping quiet scenes quiet.
- **Planning line**: every body under load must get a written sound, and "breathes heavily" in narration counts as a miss.
- **Post-History reminder**, the last thing before writing, says at least one sound is owed per strained body.
- **Prose Standards**: voice sounds no longer count as speech and are never trimmed to meet the speech balance.
- **Dirty Talk**: near the peak, words break into voice sounds while keeping the speaker's register.
- **Emotional Speech Engine**: a line dividing the work. Sentences bend under feeling, and Vocalization supplies the sounds.

### What text was removed, and does it matter?

| Removed | What the model stops doing | What replaces it | Matters for your writing? |
|---|---|---|---|
| Riot's "I'm not in it. I'm in the booth." | Keeping the persona entirely out of the narration | The lens: the persona reaches the prose only through camera choices | Yes, this was the main cause of the fade |
| Base mind's "warm, naturalistic, sensory prose" | Pulling every mind toward a warm default | Neutral concrete-detail craft + the mind's lens | Yes, a positive change |
| Story Review's length caps on mind voice | Clipping thought to telegraph fragments | "As long as each decision needs"; Lightning keeps the caps | Yes, you asked for this |
| `sola_taste` (music taste) | Nothing; it was never read | "Beauty" PList entry | No |
| Eroge's "dirty talk: vulgar, aggressive, loud" | Owning speech style in realism mode | Dirty Talk / Explicit Tone own speech | Only if you ran Raw Realism with both of those off |
| Doujin's "start at the top register, no quiet warm-up" | Loud from the first look | Quiet build-up, loud act, quiet aftermath | Yes, as you decided |
| Doujin's "suspended consequence" | Optional aftermath | Changes persist; pain stays optional | Yes, as you decided |
| Onomatopoeia's "write for aphantasia: if it isn't written, it doesn't exist" | Pushing sound into every beat | Count rules by intensity | Yes: quiet stays quiet |
| Onomatopoeia's fixed sound lists (schlp, gluck, gagk...) | Reusing a word bank | Building sounds from causes | Yes: less repetition |
| Vocalization's old example lists | Copying "Ahhn~♡", "Mnnhh~" | Triggers + spelling rules (♡ kept for Hentai Excess) | Yes |

---

## 4. Test results

How I tested:
- **CST** (character specificity test): could this entry describe any persona of the same type?
- **Swap**: could the entry or a sample line belong to another Sola mind? I checked by reading, and with a script that lists distinctive words shared between the minds' PLists.
- **Behavior**: what choice in the prose does each entry change?
- **Quiet**: does the quiet mode avoid adding friction, stakes or sound, and does the quiet sample stay quiet?

### Failures found and fixed during the build

| Test | Problem | Fix |
|---|---|---|
| Behavior | Every "taste" entry (music genres) changed no choice in the prose | Replaced with "beauty": what the camera treats as worth lingering on |
| Swap | Mystic, Velvet and Doomer all used light (lamplight, light sources) | Light belongs to Doomer only (odd-hour light); Velvet uses temperature, Mystic uses recurring objects |
| Swap | "Mending" appeared in Golden, Femboy and Scholar | Mending belongs to Golden; Femboy uses grooming and mirrors, Scholar uses winding the clock |
| Swap | Golden and Gremlin shared the long "and"-chain sentence | Golden now uses even, medium sentences in the order of a task; Gremlin keeps the chain + punchline |
| Swap | Golden and Riot both cut "speeches about feelings"; Riot and Scholar both cut explanation | Riot cuts *cushions* (softening), Scholar cuts *imprecision*, Golden cuts *pity words* |
| Swap | Golden and Kitsune both refused "sneering irony" | Kept for Kitsune; Golden refuses "rescue that costs nothing" |
| Swap | Golden and Doomer both ended on a small kindness | Golden: an offer made openly, waiting for an answer. Doomer: a moment nobody else notices, or a light left on |
| Swap | Riot's planning example ended on a door left open (Mystic's threshold) | Riot ends on a committed act |
| Swap | Riot and Doomer both used the fridge | Riot hears the fridge hum; Doomer sees a microwave clock |
| Lens | The lens said "the narration never says I", which breaks first-person POV | Now "never speaks as Sola", with mind-reading limited to what the POV allows |

### Per-mind results (after fixes)

The signature (the one entry that's unmistakably this mind's) is shown for each mind.

| Mind | Signature camera | Signature ending | CST | Swap | Behavior | Quiet |
|---|---|---|---|---|---|---|
| 🗡️ Riot | physical cost, worn things, words vs. body; the **ear** for caused room sounds | committed act / unfixed silence | Pass | Pass | Pass | Pass: upkeep + one caused sound, no friction |
| 🌟 Golden | what people give, make and mend for each other, and what they refuse | offer made openly, waiting | Pass | Pass | Pass | Pass: domestic routine, nothing added |
| 👾 Gremlin | off-kilter detail, the thing about to go wrong, *planted* setups | complication already in motion | Pass | Pass | Pass | Pass: observational only, "nothing new happens" |
| 👑 Velvet | texture, temperature, slow hands, who sets the tempo | held pause / unanswered invitation | Pass | Pass | Pass | Pass: languid comfort, nothing interrupts |
| 🔮 Mystic | recurring or untouched objects, thresholds, the thing nobody looks at | an image that rhymes / someone at a threshold | Pass | Pass | Pass | Pass: time marked by one object, no portent |
| 🖋 Scholar | exact nouns, materials, numbers, protocol, the avoided word | a precise fact / a correction | Pass | Pass | Pass | Pass: rigor in small tasks |
| 🦊 Kitsune | reaction shots, close-ups, timed weather, feelings shown fully | reaction close-up / episode-last-frame line | Pass | Pass | Pass | Pass: one sincere gesture, at most one flustered beat |
| 🪟 Doomer | odd-hour light, who's left out, leftovers, the almost-said | unnoticed moment for the left-out / a light left on | Pass | Pass | Pass | Pass: home ground, no added friction |
| 🎀 Femboy | costume, manners as weapons, the excuse vs. the want | the called bluff | Pass | Pass | Pass | Pass: grooming ritual, vanity as tenderness |
| ⚪ Plain | what changed, what people want | last concrete action | exempt | exempt | exempt | exempt |

Plain still works with every module that reads mind fields. It sets `sola_heart`, `sola_plist`, `sola_personality`, `sola_ooc`, `sola_think`, `sola_signoff`, `sola_law` and `sola_msg`. `sola_quips` and `sola_endearment` are empty, which the modules that read them already handle.

### Behavior test, Riot in full (your main mind)

| Entry | Choice it changes in the output |
|---|---|
| beauty: gear beaten up from use, a voice cracking on the honest line | which object or line gets an extra sentence |
| voice: dry, blunt, "tch" | planning and OOC wording only, never the narration |
| refuses: unearned apologies, therapy-speak, speeches, clean wounds, tied bows | NPCs don't apologize early; wounds stay visible; no speech paragraphs |
| contradiction: care done gruffly, as if it were maintenance | tenderness shows as a task (taping a hand), never as words |
| explicit lens: weight, grip, sweat, furniture taking hits | what the camera picks during sex |
| loud mode: footing, leverage, damage that stays | fight blocking; injuries carry over |
| quiet mode: upkeep + one caused sound, no friction | quiet turns stay quiet and get a concrete chore |
| rhythm: plain declaratives, hard stops | sentence shape |
| cuts: cushions, named emotions, stacked adjectives, wrap-ups | lines removed |
| endings: committed act / unfixed silence | the last shot |
| ear: caused room sounds | one ambient sound per scene, always with a source |
| camera: cost, worn things, words vs. body | what the narration lingers on |

The other minds follow the same structure, and every entry is tied to one of these kinds of choice: what the camera lingers on, which lines get cut, the sentence shape, the last shot, quiet versus loud behavior, or what the camera finds beautiful.

---

## 5. Samples: the same beat by every mind

These are hand-written demonstrations of what each lens is built to produce, in third-person present.

**The quiet beat:** the morning after a fight. Wren split his knuckles punching a door. Cass is making breakfast. Neither of them has apologized.

**⚪ Plain**
> Cass cracks two eggs into the pan and turns the heat down. Wren sits at the table with his hand flat on the wood, the knuckles scabbed dark. She sets a plate in front of him, then a fork, then the iodine from the cupboard. He looks at the iodine. She sits across from him with her own plate and starts eating. After a minute he unscrews the cap.

**🗡️ Riot**
> The pan spits. Cass flips the eggs with a fork because the spatula's still soaking from last night. Wren's hand sits on the table, knuckles split and gone purple at the edges. The radiator knocks twice and quits. She drops the plate in front of him, and a bag of frozen peas next to it. Doesn't look at him. He eats left-handed with the peas on his knuckles. When he's done he rinses the plate, both forks, and the pan.

**🌟 Golden**
> Cass makes the eggs soft, the way Wren likes them and she doesn't. She butters his toast to the edges and cuts it into strips, narrow enough to pick up without closing his right hand. She sets the plate at his place and puts the fork on the left. She pours his coffee and carries it over. Then she pulls out the chair across from his, and leaves it pulled out, and goes back to the stove.

**👾 Gremlin**
> Cass makes eggs. Wren sits at the table with his hand wrapped in a dish towel, the one with the cartoon lobster on it, because it was the closest one. The lobster is giving a thumbs up. Neither of them mentions the lobster. Cass slides the plate over. He holds the fork in his left hand like a shovel. The lobster keeps giving its thumbs up through all of it.

**👑 Velvet**
> Cass takes her time with the eggs, low heat, the butter going brown at the edges, the kitchen still cool because neither of them has turned the heat up. Wren's hand rests on the table, wrapped, the gauze gone pale gold where it's soaked through. She sets his plate down and lets her fingers stay on its rim a moment before she draws them back, and sits, and waits, coffee warming her palms, for him to be the first to say something.

**🔮 Mystic**
> Two mugs on the drying rack, the blue one and the chipped one. Cass takes down only the blue one. Wren's hand lies on the table, wrapped, beside the door key he set there last night and hasn't picked up. She cooks. He watches the chipped mug on the rack. When she sets his plate down, he gets up, takes the chipped mug down, fills it himself, and drinks it standing in the kitchen doorway.

**🖋 Scholar**
> Cass breaks three eggs into the cast-iron pan, the one with the cracked handle, and tilts it so the whites run to the rim. Wren's right hand lies on the table: second and third knuckles split, the swelling carried into the ring finger. She has set out antiseptic, a roll of two-inch gauze and the small scissors, in that order, at his right hand, which is the wrong side for a man who can't use his right hand, and she knows it. The eggs take four minutes. The gauze is still in its wrapper.

**🦊 Kitsune**
> Steam fogs the window. Cass stands at the stove with her back to him, shoulders up around her ears.
>
> Wren's bandaged hand twitches on the table.
>
> She sets the plate down too hard, and the fork jumps. Two eggs, and toast cut into a lopsided heart. She did not do that on purpose. Her ears are red.
>
> "...It's toast," she says. "Eat it."
>
> He holds the heart in his good hand like it might break.

**🪟 Doomer**
> It's still gray out. The microwave clock says 6:12 and has been wrong since the power cut in March. Cass makes eggs. Wren keeps his hand in his lap so she won't have to look at it, which she knows, which is why she looks. She puts his plate down, then the salt, and then, without making anything of it, two ibuprofen already out of the bottle, set on a folded napkin so they won't roll.

**🎀 Femboy**
> Cass is fully dressed at seven, lipstick and all, to make eggs in her own kitchen. Wren notices. He has put on the gray shirt she likes and buttoned it wrong because of the hand. She serves him without a word and sits and watches him eat one-handed with his collar crooked. When he finally asks her to fix the buttons, she sets her coffee down first, slowly, so he has to ask again.

**The loud beat:** Cass finds the eviction notice Wren hid. In the hallway he grabs for it, and the mirror comes down.

**⚪ Plain**
> "When were you going to tell me?" Cass holds the notice up. Wren reaches for it and she pulls it back. He grabs her wrist; she twists, her shoulder hits the wall, "Ah—!", and the mirror drops off its nail and breaks across the floorboards. They both stop. The notice has torn in half, one piece in each hand. "Friday," Wren says. "We've got till Friday."

**🗡️ Riot**
> "Friday?" She slaps the paper against his chest. "Since when?"
>
> He grabs for it. She doesn't let go. The notice tears, his weight carries into her, and her shoulder hits the wall. "Hnh—" The mirror comes off its nail and lands flat. Glass across the boards. Down the hall the neighbor's TV keeps laughing.
>
> Wren looks at his half of the notice. Puts it in his pocket.

**🌟 Golden**
> "It was in the bread tin," Cass says. "Under the loaf I bought." Wren grabs for the notice with his good hand and catches her sleeve instead. They hit the hall wall together, and she gasps, "Ow— Wren—". The mirror his mother gave them comes off its nail and breaks over the boots by the door. Neither of them looks at the glass. Cass lets go of her half of the notice. Then she holds her hand out, palm up, for his half, and waits.

**👾 Gremlin**
> Cass waves the notice. Wren lunges for it, and his sock slides on the hall runner that has slid every single day for two years, and he goes into her instead of the paper, and she goes into the wall, "Oof—!", and the mirror goes off its nail, and the cat asleep under the hall table goes straight up. Glass everywhere. The cat is on top of the wardrobe. The notice is in the cat's mouth. The cat is leaving.

**👑 Velvet**
> Cass doesn't raise her voice. She holds the notice between two fingers and waits until he's looking at it. Wren reaches. She lets him get close enough that his fingertips touch the paper before she steps back, and when he follows too fast, her shoulders meet the wall, "Hah—", and the mirror slides from its nail and shatters, and still she holds his eyes, the notice pressed flat to her chest, and says, "Ask me properly."

**🔮 Mystic**
> The notice has been in the bread tin for nine days. Cass holds it up in the hallway, under the mirror. Wren reaches for it and she steps back, and he reaches again, harder, and her shoulder strikes the wall. "Ah—" The mirror falls face-up and breaks in four. Neither looks down. Wren takes his hand off her arm. Behind him, the front door is still open from when he came in.

**🖋 Scholar**
> "The ninth," Cass reads. "Posted the ninth. Today is the sixteenth." Wren reaches with his left hand, his right being useless, and catches the corner; she pulls; the notice tears diagonally from the letterhead to the landlord's signature. His weight carries him the half step forward, her shoulder strikes the wall, "Nn—", and the mirror, hung on a single nail he swore he'd replace, drops and breaks into four large pieces and a great many small ones. She holds up her half. It carries the date.

**🦊 Kitsune**
> "What. Is. This."
>
> The notice, held up between them.
>
> Wren's eyes go wide. He grabs for it, and for one frame everything stops: her hair mid-swing, his hand an inch from the paper, both of them in the mirror behind her.
>
> Her shoulder hits the wall. "Kh—!" The mirror drops and bursts across the floor.
>
> Down the hall a door cracks open. A kid in pajamas stares at them, juice box halfway to his mouth.
>
> Cass's lip trembles. She doesn't let go.

**🪟 Doomer**
> Cass found the notice in the bread tin, under the heel of last week's loaf. In the hallway she holds it up and asks how long, and Wren grabs for it, and she pulls, and her shoulder hits the wall, "Hff—", and the mirror comes down. It breaks without much noise. The hallway bulb flickers once and holds. Wren stands there with his half of the paper. Then he crouches and starts picking up the glass with his bad hand, so she won't have to.

**🎀 Femboy**
> Cass holds the notice up with two fingers. "You were going to tell me after you'd fixed it, I suppose." Wren reaches for it with all of his dignity and none of his patience, and her shoulder meets the wall, "Ah—", and the mirror they both check their faces in every morning comes off its nail and breaks. For the first time this year he raises his voice. "I was handling it." She looks at the glass, then at him. "You were hiding it. Say it properly."

### Explicit style comparison (Riot's lens, Body Dynamics on)

Both versions use the same bodies: Dax is a head and a half taller than Mara and built to match.

**Raw Realism**
> Mara kneels on the bathroom tile. Dax is thick enough that her jaw is open as far as it goes just to take the head. She gets halfway before her throat closes on its own. "Ghk—" She pulls off coughing, eyes streaming, spit strung to her chin. "Fuck. Give me— hah— a second." He waits, hand loose in her hair. She goes again slower, breathing through her nose, and stops a couple of inches shallower than before. That's where it is tonight. Her knees ache on the tile. The extractor fan rattles in its housing.

**Hentai Excess**
> Mara kneels on the tile, and Dax is enormous against her face, longer than her forearm, and she takes all of it, her throat swelling around him so the outline shows under her jaw and slides down toward her collarbone with each push. *Glk. Glk. Glllk.* Her eyes roll up, tears and drool running together off her chin, steam coming off her flushed skin. "Mmf— nnhh—♡" He pulls back to the tip and air rushes in with a wet *schlrp*. Her voice, when she finds it, is wrecked. "...a-again." It stays wrecked the rest of the night.

---

## 6. Validity checks (run with `python3 scripts/check_sola_preset.py <file>`)

- The JSON is valid. The file is written with the same formatting as the original, so the diff only shows real changes.
- Every `prompt_order` entry exists in `prompts`, with no duplicates.
- Every `getvar` has a matching `setvar` earlier in `prompt_order`.
- Every prompt has balanced `{{#if}}`/`{{/if}}` and `{{`/`}}`.
- Set but never read: `sola_patch`. This was already the case before and is out of scope. (`sola_taste` was on that list before and is now gone.)

I also simulated the assembly with your setup (Riot, Hentai Excess, Dirty Talk, Onomatopoeia, Kinetic, Intimate Tension, Gemini patch) and confirmed:
- `<sola_lens>` appears in the Mind Palace;
- the BODY field appears in Story Review;
- Body Dynamics sends the *stylized* paragraph;
- the Hentai line appears in Onomatopoeia;
- both new reminders appear in Post-History.

With every explicit module off, Body Dynamics sends nothing.

**Cost:** with your setup, the assembled system prompt grows from about 71k to 87k characters, roughly 4,000 more tokens. Most of that is the minds' illustrations (in Oath) and Body Dynamics.

---

## 7. What to watch for in real chats

- **Riot still flat?** Check that the thinking opens in Riot's voice, and that SHAPE has a "lens" line naming what the camera lingers on. If the planning has it but the prose doesn't, the next lever is moving `<sola_lens>` even closer to the end, after Story Review.
- **Copied illustrations.** If you see the tape-with-teeth, the fourth bowl, or the lobster towel in a real reply, the model is copying an example. Tell me which one and I'll vary it.
- **Sound counts.** In a quiet aftermath under Hentai Excess there should be no *plap* or *glk*, just breath. If sounds leak into rest, tighten the Hentai curve.
- **Vocalization outside sex.** A fight or a cold night should now produce written sounds. If a fight still comes out silent, that's the case to report.

### Out of scope, but worth knowing
- **Sola Chatterbox 💬 is on by default** and adds a text thread under every reply. Given your "clean page" goal, you may want it off. I didn't change it.
- `index.html`, `README.md` and `modcards.js` don't mention Doujin Excess or Eroge Mode by name, so the site needs no rename.
- The same changes can be carried over to the Lite, base ST, Lumi and Tavo versions once you're happy with this one.
