# Playbook: rhythm-read

**Goal:** Convert an article Hong pastes into marked-up paragraphs he can read aloud with natural rhythm and flow.

**Triggers:** "rhythm read", "mark this up for reading", "/rhythm-read", or Hong pasting an article/paragraphs to convert.

## Procedure
1. **Read** `reference/NOTATION_RULES.md` (§3 pausing, §4 stress, §5 focus, §5.1 linking) and, if helpful, `reference/prosody-augmentation.md` (§2 connected speech).
2. For **each paragraph**, apply the notation in order:
   - **Chunk** into 3–7-word thought groups; mark each boundary with ` / ` (§3 rules: at punctuation, at clause joins *but/and/that/who/since/because*, keeping article+adjective+noun and prepositional phrases together).
   - **CAPitalize** the stressed syllable in every 2+-syllable word (§4).
   - **Bold** the one focus word per group (content word near the group's end, §5).
   - **Link** `‿` **only where speech naturally connects** (§5.1): consonant→vowel, reduced function words (*of/to/and/are*), and /r/-linking. **Don't force it** — under-mark rather than over-mark, and never link across a ` / ` pause. When in doubt, leave the space clean.
3. **Preserve the original wording exactly** — only add markup, never reword.
4. **Output**:
   - The fully **marked-up version** (this is what he reads aloud), including any `‿` links.
   - A short **"say these links"** callout listing the genuine links that were marked, each with its glided pronunciation (e.g. `an‿AVerage‿of` → *"uh-NAV-rij-uv"*) — because linking is selective, spell out *why* each one connects.
   - Keep the plain original available for reference.
5. **Optionally save** to `practice/readings/YYYY-MM-DD-<slug>.md` so he can revisit it (ask if he wants it saved).

## Output format example
> **Marked:** `The comPAny‿anNOUNCED / a MAjor **RESTRUCturing** / that would‿afFECT / THOUsands‿of **WORKers**.`
>
> **Say these links:** `comPAny‿anNOUNCED` → *"cum-pa-nya-NOUNCED"* (the vowel of "announced" pulls the /y/ glide) · `THOUsands‿of` → *"THOU-zn-zuv"* (*of* reduces to "uv"). Note `MAjor **RESTRUCturing**` is left un-linked — /r/→/r/ doesn't naturally blend.

## Tips
- Density of pausing depends on the material: denser/technical text → more pauses; casual narrative → fewer. Default to clear, slightly generous pausing for practice.
- If a sentence is long, prefer more thought groups over fewer.
