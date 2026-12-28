# Narrative and World

Owner module: `modules/narrative-and-world.md`. Story beats use `STB-<NNN>`; characters `CH-<NN>`; story pieces `SP-<CC>-<NN>`; sites `LVL-<CC>-<NN>`. All player-facing text lives in localization keys under `story.stb_<NNN>.line_01` / `line_02`; the English copy below is the source string.

## 1. Premise, role, tone and world rules

- **Premise:** Forma is a world where every living creature, building, mountain and natural element is made from geometric shapes. Long ago an ancient civilization built **the Great Frame**, a lattice that held every piece in a rightful socket. The Frame also carried a **Decree of Perfect Form**: only regular shapes had sockets; irregular "Misfit" shapes and the "Unshaped" (creatures born without a fixed form) were left out. When the Frame's keepers refused to change its rules, **the Curator** — its last keeper — deliberately shattered it, scattering pieces and the memories inside them. The world became incomplete, but it also became changeable.
- **Player role:** **Patch**, a small Unshaped creature who wakes in the Empty Space. Patch can collect loose pieces, rotate/resize/combine them, and shift his own body between Square, Circle, Triangle and Misfit forms. He has no permanent shape; the story asks whether that makes him "missing" or "free".
- **Tone:** warm, gentle, storybook, hopeful; gentle humor and kind stakes. The Curator is a caring, misguided keeper, never a threatening villain. No violence, death, horror, jump scares, mockery or shame. Conflict is about belonging, exclusion, rigid rules and learning to make room.
- **World rules (consistent across all sites):**
  1. Every shape object has a **belonging mark** (a memory glyph) if it came from someone or something that was broken.
  2. A piece fits a socket only when family, size, orientation (where fixed) and belonging mark agree, or when an Open socket makes room for any family of the right size (owned by `mechanics.md` §3).
  3. **Story Pieces remember their people.** Placing one in its belonging socket (or the Open Heart on a Shift site) brings back a two-line memory and changes the structure's plan if the old plan has no room for it.
  4. **The Great Frame was not evil; its rules were too rigid.** The Frame's keepers believed sameness prevented collapse. The shattering proved that a structure that cannot flex breaks — and that difference can be the missing piece that lets a structure hold.
  5. **Patch is the missing piece that was never designed to exist.** The Heart Socket of the Frame has never held a piece; in the finale Patch fills it in Misfit form and the Frame becomes an open lattice that holds many shapes.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | **Patch** | Player character; shape-shifter | **Wants** a fixed shape and a place that will keep him. **Flaw:** believes he must become what others need to be accepted. **Change:** chooses to belong as himself, filling the Heart Socket as Misfit. | Curious, kind, playful, quietly brave; asks simple questions that uncover big truths | Small soft blob, warm cream body `#FFF4E3`, glowing amber core `#F4C95D`, coral cheek dots `#F26B5B`, big dark eyes `#243047`, tiny arms/feet; forms: coral Square, sunny Round, teal Triangle, plum Irregular | Core pulses when near a belonging piece; squash-and-stretch morphs; hugs pieces before placing them | Soft core chime/hum; form sounds `SFX-CHAR-001..004` |
| `CH-02` | **Quill** | Guide and companion; keeper of the catalogue | **Wants** every piece catalogued and returned to its correct place. **Flaw:** treats the old blueprint as absolute. **Change:** learns that blueprints serve the living and that a "correct" place can be a new one. | Earnest, bookish, warm, a little fussy; flutters faster when excited | Palm-sized folded paper-bird, ivory pages `#FFFDF7`, teal wing edges `#2A9D8F`, ink-dot eyes, coral bookmark tail `#F26B5B`, tiny gold spectacles | Tilts head and ruffles pages when thinking; leads the way with a wing; lands on Patch's shoulder | Page-flutter chirp `SFX-CHAR-005` |
| `CH-03` | **Mara** | Lantern Hollow's round mechanical caretaker; recurring settlement character | **Wants** to remember her first purpose. **Flaw:** equates purpose with her original design. **Change:** remembers she kept the lanterns lit even while missing a piece, and chooses to be the village's lantern-keeper in her own way. | Warm, practical, gently wry; talks to machines like old friends | Round brass-sun mechanical creature `#E7A93B` with teal patina `#2A9D8F`, a missing circular hatch with a sun-shaped memory mark, lantern-glass belly, stubby arms, round eyes | Rocks side to side; belly lantern glows when a memory returns; taps missing hatch gently | Ticking purr/hum `SFX-CHAR-006` |
| `CH-04` | **Tovan** | Stonebrow's triangular mountain elder | **Wants** the mountain restored exactly so the village stays safe. **Flaw:** fears any change. **Change:** accepts a shelter built around the gap; learns the mountain protected people by making room, not by being perfect. | Patient, crusty, kind; tells long mountain stories; soft laugh like gravel | Broad triangular stone elder, warm grey stone `#8A8F98`, teal moss shoulders `#2A9D8F`, coral lichen spots `#F26B5B`, round pebble eyes, small mossy eyebrows | Slow breathing; taps the ground softly; shelters small creatures under his ledge | Low rumbling chuckle `SFX-CHAR-007` |
| `CH-05` | **Nix** | Irregular Archive child; rejected Misfit | **Wants** a place without being flattened into a square. **Flaw:** hides his irregular shape under a box. **Change:** proudly becomes the key that shifts the Frame and shows others that irregular shapes can open doors. | Bright, mischievous, quick, vulnerable; asks blunt questions | Small plum irregular L-shaped creature `#8E6BBF`, one round eye and one square eye, tiny teal scarf `#2A9D8F`, chipped corner with a warm glow inside | Peek-a-boo around corners; spins when happy; draws zigzags in the air | Bright giggle/pop `SFX-CHAR-008` |
| `CH-06` | **The Curator** | Last keeper of the Great Frame; gentle antagonist and final ally | **Wants** to keep the world from breaking again by enforcing perfect shape. **Flaw:** believes difference caused the shatter. **Change:** learns the Frame broke because it could not flex; helps Patch reshape it into an open lattice. | Courteous, weary, poetic, deeply caring; speaks in measured frame/architecture metaphors | Tall rectangular lantern-frame body, ivory face `#FFF4E3`, gold frame edges `#F4C95D`, teal scarf `#2A9D8F`, hinge arms, glass chest holding a tiny model of the Great Frame | Bows slightly when greeting; frame opens like double doors when moved; dims chest light when ashamed | Soft bell-like tone `SFX-CHAR-009` |

**Cast-arc check:** every character has a one-sentence want, a flaw and a change; Patch, Quill, Mara, Tovan, Nix and the Curator each appear in the animation and sound tables (`animation-audio.md`) and the asset register (`art-assets.md`).

## 3. Story arc and beats

The story is **linear with one hopeful ending** (DEC-012); replay value comes from the Belonging Album, not branching. Every beat is at most **two short lines**, skippable at any time and stored in the Album where it is a memory beat.

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `STB-001` | Hook: Patch wakes in the Empty Space; Quill explains the shattered Frame | New Game → `LVL-01-01` | Intro overlay on the first site; map opens | Curiosity, welcome |
| `STB-002` | Rising action: the Empty Space's houses have gaps; begin restoring them | CH-01 opening | Chapter 1 map and first site preview | Gentle purpose |
| `STB-003`..`STB-008` | Chapter 1 memories: first tile, round window, two halves, split square, three ways through, the house that left a space | `LVL-01-01`..`LVL-01-06` | Each site restores a house/street; first Design Shift at 01-06 | Warmth, first "aha", belonging seed |
| `STB-009` | Quill notices the street waking up and wonders whether old plans can change | CH-01 closing | Empty Space map fully lit; Chapter 2 opens | Satisfaction, foreshadowing |
| `STB-010` | Chapter 2 opening: Lantern Hollow and Stonebrow need their missing pieces | CH-02 opening | Lantern Hollow map layers animate | Relatedness, curiosity |
| `STB-011`..`STB-016` | Chapter 2 memories: Mara's round hatch, Tovan's mountain corner, both-bank bridge, rain roof, family's last square, lantern workshop | `LVL-02-01`..`LVL-02-06` | Workshop and village structures wake; whole-only Story Piece at 02-05 | Empathy, ownership, community |
| `STB-017` | Mara chooses to be lantern-keeper again; Quill doubts the old plans | CH-02 closing | Lantern Hollow fully restored; Archive path opens | Warmth, unease |
| `STB-018` | Chapter 3 opening: the Quiet Archive holds the first blueprints; something was crossed out | CH-03 opening | Archive layers appear; Irregular pieces enter the satchel | Mystery, unease |
| `STB-019`..`STB-023` | Chapter 3 memories: rejection ledger, crooked door, rigid wall, Mara's first purpose, bent village | `LVL-03-01`..`LVL-03-05` | Archive exhibits wake; Misfit form unlocked at 03-02 | Empathy for the rejected, growing resolve |
| `STB-024` | Midpoint reveal: the Curator admits he broke the Frame so no one else would be forced to fit; Quill realizes why | `LVL-03-06` (memory beat at completion) | The First Blueprint reveals the excluded Irregulars; Curator appears in person | Reframing, awe, compassion |
| `STB-025` | Curator tells Patch to come to the Heart; Patch sees the Frame decided who could connect | CH-03 closing | Great Frame path opens; Chapter 4 map reveals the Heart | Resolve, anticipation |
| `STB-026` | Chapter 4 opening: the Heart Socket has never held a piece | CH-04 opening | Great Frame layers and open lattice appear | Anticipation, tenderness |
| `STB-027`..`STB-031` | Chapter 4 memories: stair of shapes, open heart, the shape Patch chose, keeper's last fit, Frame remembers | `LVL-04-01`..`LVL-04-05` | Frame galleries open; Patch token becomes placeable at 04-03 | Mastery, self-discovery, belonging |
| `STB-032` | Climax: Patch places his Misfit hand in the Heart Socket; the Frame opens into a lattice with room for every shape; Curator names him the missing piece never supposed to exist | `LVL-04-06` | Whole Frame blooms into the New Shape lattice; all four layers animate | Peak, release, belonging |
| `STB-033` | Epilogue: different shapes stand together; perfect was never one shape | After `LVL-04-06` | Forma map becomes a living open Frame; Album complete; credits available | Closure, hope |

## 4. Story delivery table (exact text)

Every beat is delivered as an on-screen text overlay (`SCR-PLAY-03` for memory beats, `SCR-PLAY-06` for the epilogue), with **Skip** and **Continue** always visible. Max two short lines per beat. Memory keys follow `story.stb_<NNN>.line_01/02`.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | New Game → `SCR-PLAY-01` (before LVL-01-01) | Quill / Patch | Quill: "You're awake! The Great Frame shattered, and pieces are everywhere." · Patch: "Then I'll find where they go." | Yes | Welcome, hook | Pre-tutorial, no pressure |
| `STB-002` | CH-01 opening (`SCR-MAP-01` / preview) | Quill | "Forma is made of shapes. When the Frame broke, every place lost a piece." · "Let's start small — a doorstep with one gap." | Yes | Gentle purpose | Before first Tutorial site |
| `STB-003` | `LVL-01-01` memory beat | Story Piece `SP-01-01` | "The first tile of our house was square and warm." · "It never asked anyone to be anything else." | Yes | Warmth | After first easy win |
| `STB-004` | `LVL-01-02` memory beat | Story Piece `SP-01-02` | "The round window let everyone see in." · "No corners meant no one had to stand just so." | Yes | Inclusion | After first form gate |
| `STB-005` | `LVL-01-03` memory beat | Story Piece `SP-01-03` | "Two halves, one door." · "We were never whole separately — and that was all right." | Yes | Belonging | After combine insight |
| `STB-006` | `LVL-01-04` memory beat | Story Piece `SP-01-04` | "When the roof needed two triangles, the square learned to let go." · "It was still a roof. It was still home." | Yes | Flexibility | After split/rotate |
| `STB-007` | `LVL-01-05` memory beat | Story Piece `SP-01-05` | "Square, round, wedge — our house had a way through." · "Every kind of guest could come in." | Yes | Acceptance | After Easy mixed board |
| `STB-008` | `LVL-01-06` memory beat | Story Piece `SP-01-06` | "They rebuilt our house around the empty space." · "That's how the open heart began." | Yes | Surprise, belonging | After first Design Shift |
| `STB-009` | CH-01 closing (`SCR-MAP-01`) | Quill / Patch | Quill: "Look — the street is waking up! One house is never just one house." · Patch: "Maybe a place can make room for more than its old plan." | Yes | Satisfaction, foreshadowing | After 6 sites |
| `STB-010` | CH-02 opening | Quill / Patch | Quill: "Next: Lantern Hollow and Stonebrow. Their missing pieces still remember their people." · Patch: "Then let's bring them home." | Yes | Relatedness | Chapter transition |
| `STB-011` | `LVL-02-01` memory beat | Mara (`SP-02-01`) | "I was built to keep the lanterns turning." · "Even without my round hatch, I kept the light on." | Yes | Purpose | After Easy Open site |
| `STB-012` | `LVL-02-02` memory beat | Tovan (`SP-02-02`) | "The mountain sheltered us with one sharp shoulder." · "We thought we needed the same corner back." | Yes | Security vs. change | After Medium Shift |
| `STB-013` | `LVL-02-03` memory beat | Story Piece `SP-02-03` | "The bridge belonged to both banks." · "Neither side owned the middle." | Yes | Cooperation | After Medium transform board |
| `STB-014` | `LVL-02-04` memory beat | Story Piece `SP-02-04` | "We left the roof open in places." · "Rain came in; friends came in too." | Yes | Openness | After Medium Open board |
| `STB-015` | `LVL-02-05` memory beat | Family (`SP-02-05`) | "This tiny square was our table, our window, our last wall." · "Keep it whole — it already belongs." | Yes | Empathy, restraint | After Medium whole-only site |
| `STB-016` | `LVL-02-06` memory beat | Story Piece `SP-02-06` | "Every lantern here was lit by a different shape." · "That's why the workshop never went dark." | Yes | Community, awe | After Hard Shift |
| `STB-017` | CH-02 closing | Mara / Quill | Mara: "I remember now. I was a lantern-keeper. I can be one again — my own way." · Quill: "The Frame's old plans are starting to look... incomplete." | Yes | Warmth, doubt | After 6 sites |
| `STB-018` | CH-03 opening | Quill / Patch | Quill: "The Quiet Archive holds the first blueprints. Something here was crossed out." · Patch: "Let's read what they didn't want to keep." | Yes | Mystery | Chapter transition |
| `STB-019` | `LVL-03-01` memory beat | Nix (`SP-03-01`) | "The Ledger says my shape was 'unsuitable.'" · "I kept my page anyway." | Yes | Defiance, empathy | After Medium Irregular site |
| `STB-020` | `LVL-03-02` memory beat | Nix / Story Piece `SP-03-02` | "The crooked door was built to keep Misfits out." · "I always thought it looked like it was hiding." | Yes | Relief, acceptance | After Easy relief site |
| `STB-021` | `LVL-03-03` memory beat | Story Piece `SP-03-03` | "They made the wall straight. It kept breaking." · "When we let it bend, everyone had room." | Yes | Insight | After Hard Shift |
| `STB-022` | `LVL-03-04` memory beat | Mara (`SP-03-04`) | "A round piece can turn a square machine." · "It doesn't have to stay where they put it." | Yes | Relatedness, freedom | After Medium transform site |
| `STB-023` | `LVL-03-05` memory beat | Story Piece `SP-03-05` | "The village wasn't perfect. It was ours." · "That's why it held." | Yes | Belonging | After Hard Shift |
| `STB-024` | `LVL-03-06` memory beat | The Curator / Quill | Curator: "I built the Frame to hold every piece in its place. When it rejected the Irregulars, I broke it — so no one else would be forced to fit." · Quill: "You shattered the world to stop it from shattering people." | Yes | Midpoint reframing | After Expert Shift |
| `STB-025` | CH-03 closing | Patch / Curator | Patch: "The Frame wasn't keeping everything connected. It was deciding who was allowed to connect." · Curator: "I thought if I couldn't fix its rules, I could at least open its walls. Come to the Heart." | Yes | Resolve, compassion | Chapter climax |
| `STB-026` | CH-04 opening | Quill / Patch | Quill: "The Great Frame is open. Its Heart Socket has never held a piece." · Patch: "Then maybe it's been waiting for the wrong kind of piece." | Yes | Anticipation | Chapter transition |
| `STB-027` | `LVL-04-01` memory beat | Story Piece `SP-04-01` | "The stair was built for four shapes." · "The Misfits climbed it too — carefully, sideways, and laughing." | Yes | Joy, perseverance | After Hard gate gauntlet |
| `STB-028` | `LVL-04-02` memory beat | Story Piece `SP-04-02` | "An open socket doesn't ask what you are." · "It asks whether you fit the space you're in." | Yes | Acceptance | After Medium relief site |
| `STB-029` | `LVL-04-03` memory beat | Curator / Patch | Curator: "I watched you change shapes to help others. I never asked: what shape do you choose when no one needs you to be one?" · Patch: "I don't have a fixed shape. I have a place I'm going." | Yes | Self-discovery | After Hard Patch Socket site |
| `STB-030` | `LVL-04-04` memory beat | Story Piece `SP-04-04` | "The Frame's keeper once thought keeping meant holding tight." · "Letting go is also a way to hold." | Yes | Compassion | After Hard Shift |
| `STB-031` | `LVL-04-05` memory beat | Story Piece `SP-04-05` | "Every shape that was ever rejected left a mark here." · "They were never flaws in the Frame. They were the Frame learning." | Yes | Awe, belonging | After Expert Shift |
| `STB-032` | `LVL-04-06` memory beat (climax) | Narrator / Curator | Narrator: "Patch placed his Misfit hand in the Heart Socket. The Frame did not reject him — it opened, lattice by lattice, into a home with room for every shape." · Curator: "You are the missing piece that was never supposed to exist. Thank you for showing us what the Frame was for." | Yes | Peak, release | After Expert finale board |
| `STB-033` | `SCR-PLAY-06` epilogue (after STB-032) | Quill / Patch | Quill: "The Frame doesn't make everyone the same anymore. It makes sure different shapes can stand together." · Patch: "Perfect was never one shape. It was every piece finding where it belongs." | Yes | Closure, hope | Post-finale, no input needed |

## 5. Mystery boxes per chapter

| Chapter | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| CH-01 The Empty Space | Why did the Great Frame shatter? | `STB-001` (prologue: "the Great Frame shattered") | `STB-009` (Quill: old plans look incomplete) | Partly `STB-024` (Curator admits he broke it) and fully `STB-032`/`STB-033` (the Frame could not flex; opening it lets difference belong) |
| CH-02 Pieces of Everyone | Why do missing pieces carry memories? | `STB-010` ("their missing pieces still remember their people") | `STB-017` (Quill doubts the old plans) | `STB-031` (every rejected shape left a mark; they were the Frame learning) |
| CH-03 The Imperfect World | Who decided which shapes belonged? | `STB-018` ("something here was crossed out") | `STB-024` ("the Frame rejected the Irregulars") | `STB-024`/`STB-025` (the Curator's Decree of Perfect Form and his choice to break it) |
| CH-04 The Final Piece | What is Patch's missing piece? | `STB-026` ("the Heart Socket has never held a piece") | `STB-029` (Curator asks what shape Patch chooses) | `STB-032` (Patch fills the Heart as Misfit) and `STB-033` ("every piece finding where it belongs") |

Every mystery is planted, recalled and answered; no unresolved chapter question remains at the epilogue.

## 6. How the world visibly changes

| Milestone | Visible change in game world | Feedback IDs |
|---|---|---|
| Site completion (any) | Fit Board structure lights up; chapter far/mid/near layers gain a restoration color accent; foreground ambient loop wakes (wind-toys, lantern glow, paper birds, frame light); a memory petal motif appears on the map node | `ANM-OBJ-012`, `ANM-AMB-*`, `SFX-GP-011`, `DM-011` |
| Site completion (Shift) | Old blueprint lines fold away; new sockets/structures unfold; the site's restored silhouette is visibly different from the faded blueprint | `ANM-OBJ-011`, `SFX-GP-009`, `DM-008` |
| Chapter completion | All six map nodes show restored state; chapter map layers animate together; a 3.2 s chapter milestone plays; next chapter's map opens | `ANM-MAP-004/005`, `ANM-END-002`, `DM-012` |
| Story Piece placement | The piece's memory mark glows; on completion the memory wisp flies into the Album; Album page unlocks | `ANM-VFX-007`, `SFX-OBJ-005`, `DM-009` |
| CH-03 midpoint | Archive's crossed-out blueprint wall reveals the excluded Irregular shapes; Curator's frame light dims then steadies | `STB-024`, `ANM-AMB-021..024` |
| Finale `LVL-04-06` | Heart Socket accepts Patch; the Great Frame becomes an open lattice; all chapter layers bloom; map becomes a living open Frame | `ANM-END-003`, `ANM-VFX-006`, `DM-018` |

## 7. Narrative state, localization and continuity

- **Narrative state variables (save):** `story_seen[STB-NNN]` (bool), `site_completed[LVL-CC-NN]` (bool + result `STANDARD`/`NEW_SHAPE`), `album_unlocked[SP-CC-NN]` (bool), `form_unlocked[FORM-0N]` (bool), `tutorial_complete` (bool), `finale_complete` (bool), `final_choice` (none — no branching; set `TRUE` for the single ending). No choice flags exist.
- **Localization keys:** `story.stb_<NNN>.line_01`, `story.stb_<NNN>.line_02`, `story.stb_<NNN>.speaker_01`, `story.stb_<NNN>.speaker_02`; memory titles `album.sp_<CC>_<NN>.title`; UI strings in `ui.*`; no story text baked into images.
- **Continuity validation:** every `story_beat_id` in `data/levels.json` resolves to a row in §4; every `STB-*` appears once; every site has one memory beat; `tools/validate_package.py` checks the `STB-001..STB-033` sequence and the 24 `SP`/memory mappings (`TC-DAT-003`).
- **Text limits:** each line ≤ 110 characters at 1080p base (the two lines fit a 2-line caption panel at 150% text scaling with wrapping; long translations use the expansion rule in `accessibility-localization.md`). No VO; character timbres convey emotion.
- **Skips and replays:** all beats skippable; memory beats replayable from the Belonging Album (`SCR-MENU-02/03`) after unlock; tutorial and story text can be revisited from `SCR-SYS-04` (How to Play) where relevant.
- **Sensitivity:** exclusion and "not fitting in" are treated gently; no slurs, no shaming of the Curator, no scapegoating of a group; the resolution is structural (the Frame changes), not a single character being defeated.

## 8. Narrative acceptance criteria

- [x] Every character has a want, flaw and change (`CH-01`..`CH-06`, §2).
- [x] Every beat (`STB-001`..`STB-033`) maps to a site/screen, is skippable and is at most two short lines (§4).
- [x] Each chapter's mystery box is planted, recalled and answered (§5).
- [x] Story text is in localization keys, not baked into art (§7).
- [x] Characters appear in animation and sound tables where used (`animation-audio.md`, `CH-01`..`CH-06`).
- [x] No guilt, shame, panic or scary content beyond the 8+ audience rating; the Curator is kind and misguided.
- [x] The midpoint (`STB-024`) reframes earlier sites; the climax (`STB-032`) uses every mechanic and resolves the core theme.

**Compliance note:** this file owns story premise, cast, 33 beats, exact two-line delivery text, mystery boxes, world-change milestones and narrative state. It defers how Story Pieces are placed to `mechanics.md` §3.7, site mapping to `levels.md` and string layout to `accessibility-localization.md`. All 33 beats are `Specified`; no beat depends on a purchase or ad.
