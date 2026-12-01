# Playbook: rhythm-build

**Goal:** Train Hong to *construct* rhythm himself — he marks pausing, stress, and focus on plain sentences; Claude course-corrects.

**Triggers:** "rhythm build", "stress quiz", "/rhythm-build", "quiz me on rhythm".

## Procedure
1. **Read** `reference/NOTATION_RULES.md` so corrections cite the right rule.
2. **Generate 2–3 plain, natural sentences** (no markup). Vary length and structure; make them realistic and useful (everyday, work, opinion). Avoid anything Hong just saw. Hong may want to take them **one at a time** — that's fine.
3. **Present them plain** and ask Hong to mark, for each:
   - pauses ` / ` (thought groups),
   - word stress (CAPitalized syllable),
   - the focus word of each group (**bold** or he can just name it).
4. **Wait** for his answer. Do not reveal first.
5. **Course-correct — always sort each difference into one of three buckets.** Hong specifically wants to know *"is this actually wrong, or just a style choice?"* Lead with wins, then label every diff:
   - **FIXED (a real error — cite the rule):** word stress *inside* a word is a fact about the word, not a preference. E.g. `afterNOON` not `AFTERnoon` (§4), suffix-driven stress (§4.2), verb-prefix stress (§4.1a). Correct these directly.
   - **FLEXIBLE (defensible — don't "correct," offer):** where pauses go (§3.6) and *which* content word is the focus (§5) carry genuine speaker choice. If Hong's choice is defensible, affirm it; present the default as an alternative, not a fix.
   - **TRIVIAL (don't harp):** hyphens in stress caps (`MEET-ing` vs `MEETing`). Hong adds them casually for readability and knows they aren't canonical. Note the no-hyphen form once at most; never treat it as an error.
6. **Optional:** if he repeatedly misses a *fixed* pattern, offer to log it via **log-feedback** (e.g. tag `stress` or `pausing`).

## Notes
- **One focus word per thought group** — so the number of **bold** words equals the number of groups, and **more pauses → more focus words** (it's one peak *per chunk*, not one per sentence). Keep the model answer internally consistent: never leave a group without a focus, and always sit the focus near the group's end (§5). Hong noticed inconsistency here before — don't repeat it.
- **Stress inside a word is fixed; focus between words is flexible.** Make this distinction explicit when it comes up — it's the mental model Hong locked onto.
- There's natural variation in pausing (§3.6) — accept his choices where they're defensible; only correct clear rule violations or unnatural chunking.
- Keep each round short (2–3 sentences, or one at a time) so it's a quick daily rep.
