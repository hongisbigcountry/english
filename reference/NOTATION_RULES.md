# Notation Rules Reference

_The canonical encoding of pausing, word stress, and focus words for this project._
_Primary source: English Coach Nicole (Nicole Kaup) — "Pausing & Focus Words" deck + "Mastering Word Stress" guide + two video transcripts. Augmented with standard English prosody research (see Appendix B)._

This is the single source of truth. Every vocab usage sentence, every `rhythm-read` markup, and every
`rhythm-build` answer key uses exactly the conventions below.

---

## 1. The layers

Clear spoken English layers these things onto plain text:

1. **Pausing** — break the sentence into short *thought groups* (a.k.a. chunks).
2. **Word stress** — inside each multi-syllable word, one syllable is stressed.
3. **Focus word** — inside each thought group, one word gets the most emphasis.
4. **Linking (connected speech)** — where words *naturally* blend inside a group, glide them together. This is an **optional overlay**, not a mechanical step: mark it **only where a real link occurs** (see §5.1). Layers 1–3 are always applied; layer 4 is applied selectively.

Pausing and focus words are linked: **every thought group has exactly one focus word, and it sits at or
near the end of the group, right before the pause.** More pauses → more focus words.

---

## 2. Notation symbols (use these exactly)

| Layer | Symbol | Rule |
|---|---|---|
| **Pause** | ` / ` (single slash, space on each side) | Marks the boundary between thought groups. A period/comma is also a pause and gets a `/` too. |
| **Word stress** | `CAPitalize` the stressed syllable | Nicole's convention — capitalize the stressed syllable, lowercase the rest, **no hyphens**: `colLECT`, `MONey`, `opporTUNity`, `MARket`. Single-syllable words are written normally. |
| **Focus word** | `**word**` (bold) | The one emphasized word per group. Bold in text; highlighted in the flashcard app. Keep the stress caps inside it: `**SPEAKing**`, `**MONey**`. |
| **Linking** | `‿` (undertie, no spaces) between the two words | Marks a **natural** blend inside a thought group: `hold‿ONto`, `an‿AVerage‿of`. Optional overlay — only where speech really connects (§5.1). Never crosses a ` / ` pause. |

**Worked example:**

> `I / colLECT **MONey** / EVery SINGle **DAY**.`

- Three thought groups separated by `/`.
- Stressed syllables capitalized (`colLECT`, `MONey`, `EVery`, `SINGle`).
- Focus word of each group bolded (`MONey`, `DAY`).

> ℹ️ **Style note:** Nicole uses no hyphens (`colLECT`, not `co-LLECT`). We match her. If Hong later
> prefers hyphenated syllables for readability (`col-LECT`), it's a one-line change here — flag it.

---

## 3. Pausing rules (where to put ` / `)

From the "Pausing & Focus Words" deck:

1. **Always pause at periods and commas.**
2. **Add extra pauses** to highlight the most important information.
3. **Thought groups are typically 3–7 words long.** Longer sentences get split into several groups.
4. **Pause where two clauses are joined** — before/around connectors: *but, and, that, who, since, because, so, when, if, where.*
   - `The enGINeer had to GO on a long **TRIP** / that would LAST a **WEEK**.`
5. **Keep these together — never split them:**
   - **Article/adjective + its noun:** `an atTRACTive **GIRL**`, `SEVen **APPles**`.
   - **A whole prepositional phrase:** `with the SAME **WOMan**`, `on a LONG **TRIP**`.
6. **It's not an exact science.** Pausing varies by speaker and situation — less in quick casual talk,
   more when explaining, teaching, or presenting. The rules above are reliable defaults.

**Reference passage (Nicole's, thought groups marked):**

> `A DOCtor and an enginEER / are BOTH in **LOVE** / with the SAME **WOMan**, / an atTRACTive **GIRL** / named **SArah**. / The enginEER / had to GO on a long **TRIP** / that would LAST a **WEEK**. / beFORE he **LEFT**, / he gave SArah SEVen **APPles**.`

---

## 4. Word stress rules

Every word of 2+ syllables has one stressed syllable (vowel held **longer**, slightly **louder**, **higher** pitch).
Listeners recognize words by their stress pattern, so wrong stress = "please repeat that."

### 4.1 Short words (2 syllables)

- **2-syllable NOUNS → stress the 1st syllable** (~90% reliable): `LEAder, REAson, OFfice, MARket`.
  - _When in doubt with a short noun, stress the first syllable._
- **2-syllable VERBS → usually stress the 2nd syllable** (~60%), and two sub-rules make it predictable:

  **(a) Weak beginnings → stress the 2nd syllable.** If the verb starts with one of these prefixes:
  | Prefix | Examples |
  |---|---|
  | a- | adMIT, aPPLY, atTRACT |
  | be- | beCOME, beGIN |
  | co-/con-/com- | colLECT, conTROL, comPARE |
  | de-/di- | deCIDE, deMAND, diVIDE |
  | em-/en- | emPLOY, enJOY, enSURE |
  | ex-/es- | exPLAIN, esCAPE |
  | for- | forGIVE, forGET |
  | im-/in- | imPROVE, inCLUDE |
  | pre-/pro- | prePARE, proVIDE, proDUCE, proTECT |
  | re- | rePEAT, reTURN, rePLY |
  | su- | subMIT, supPORT |

  **(b) Weak endings → stress the 1st syllable.** If the word ends with:
  | Ending | Examples |
  |---|---|
  | -en/-on/-ion | LISTen, HAPpen, MENtion |
  | -er | ANswer, OFfer, ENter |
  | -el/-le | TRAVel, CANcel, SETtle |
  | -et/-it | VISit, LIMit, EDit |
  | -ge | MANage, CHALlenge, DAMage |
  | -ow | BORrow, FOLlow, SWALlow |

- **Noun vs verb pairs** shift stress: `RECord` (n.) vs `reCORD` (v.); `PERmit` (n.) vs `perMIT` (v.); `PROgress` (n.) vs `proGRESS` (v.); `PREsent` (n./adj.) vs `preSENT` (v.).

### 4.2 Longer words (3+ syllables) — look at the SUFFIX

The **ending decides the stress.** Identify the suffix, then count back from it:

- **Type 1 suffixes ("i-suffixes") → stress the syllable ONE before the suffix:**
  `-ion, -ity, -ic, -ial, -ian, -ible, -ious, -ify, -ish, -ient`
  - `opporTUNity` (-ity), `inforMAtion` (-ion), `ecoNOMic` (-ic), `fiNANcial` (-ial), `amBItious` (-ious), `esTABlish` (-ish), `disCUSsion` (-ion), `speCIFic` (-ic), `efFICient` (-ient), `seCURity` (-ity).
- **Type 2 suffixes ("ai-suffixes") → stress the syllable TWO before the suffix:**
  `-ate, -ary, -ar, -ize`
  - `inVEStigate` (-ate), `VOLuntary` (-ary), `specTACular` (-ar), `aPOLogize` (-ize), `SPEcialize` (-ize), `colLABorate` (-ate), `parTICular` (-ar), `subSIDiary` (-ary).

> **Method:** Count syllables from the *end*. Find the suffix. Move back 1 (Type 1) or 2 (Type 2) syllables — that syllable is stressed.

---

## 5. Focus word rules

- **One focus word per thought group** — the single most emphasized word.
- It's a **meaning-filled content word**: a noun, main verb, or adjective (not articles, prepositions, pronouns, auxiliaries).
- It's **usually at or near the END of the group**, right before the pause.
- It carries **key or new information**.
- Deliver it with **extra stress + a slight pause after** — this is what signals "this is the important part."
- Function words (a, the, of, to, and, is, was, he…) are said quickly and reduced; they are never the focus.

---

## 5.1 Linking (connected speech) — mark only real links

Linking (`‿`) shows where words **naturally** blend so speech flows instead of sounding word-by-word.
It is an **overlay applied selectively** — the guiding rule is **don't force it.** Only mark a link when
native speech genuinely connects the two words. When in doubt, leave it out; a missing `‿` is fine, a
forced one teaches the wrong rhythm.

**Mark a link when one of these real cases occurs** (full detail in `prosody-augmentation.md` §2a–2c):

1. **Consonant → vowel** — a word ending in a consonant *sound* meets a word starting with a vowel *sound*; the consonant slides over to start the next word.
   - `hold‿ONto` (*"hoal-DON-to"*), `an‿AVerage` (*"a-NAV-rij"*), `TURN‿it‿OFF` (*"TUR-ni-TOFF"*).
2. **Reduced function word** — a weak-form word (*of → "uv", to → "tuh", and → "un", are → "er"*) leans onto its neighbor.
   - `AVerage‿of`, `is‿inCREAsing`, `MANy‿of‿us`.
3. **/r/-linking** — a word ending in *r* meeting a vowel: `more‿unUSED`, `are‿acCUmulating`.

**Do NOT mark** (leave the space clean):
- Across a ` / ` pause — the pause is a reset; linking never crosses it.
- Consonant → consonant with no natural blend: `BROken deVICes`, `reMOTE conTROLS`.
- When it would be a stretch or sound unnatural. Under-marking is the safe default.

> **In rhythm-read and vocab sentences:** apply layers 1–3 to everything, then add `‿` **only** on the
> genuine links. Because it's selective, it's worth **calling the key links out explicitly** below the
> passage (a short "say these" list with the glided pronunciation) so Hong hears why they connect.

---

## 6. Quick procedure (apply in this order)

1. **Chunk** the sentence into 3–7-word thought groups; mark each boundary with ` / ` (rules in §3).
2. In each word of 2+ syllables, **CAPitalize the stressed syllable** (rules in §4).
3. In each group, pick the **one focus word** (content word, near the end) and **bold** it (rules in §5).
4. **Selectively** add linking `‿` only where speech naturally connects (rules in §5.1) — never forced, never across a pause.

---

## Appendix A — Vocab entry sentence checklist

Every usage sentence in the vocab base must:
- Sound **natural and conversational** — something Hong would actually say. No textbook/robotic phrasing.
- Be fully marked: `/` pauses + CAPS stress + `**bold**` focus word(s).
- Show the target word/phrase used correctly in a real context, ideally with the target word as a focus word.

## Appendix B — Research augmentation

_(Populated from prosody research subagents — connected speech, thought-group principles, and short-A/short-E contrast — to complement Nicole's materials. See `/reference/prosody-augmentation.md`.)_
