# Playbook: add-vocab

**Goal:** Ingest new words/phrases Hong shares and merge them into the vocab base.

**Triggers:** "add vocab", "add these words", "/add-vocab", or Hong pasting a list of words/phrases.

**Inputs:** A list in any format — plain words, words with his own notes/definitions, Korean glosses, phrases, idioms. Mixed formats are fine.

## Procedure (Claude follows this)

1. **Read** `reference/NOTATION_RULES.md` for the notation conventions and `data/vocab.json` for existing entries.
2. **Parse** the input into individual terms. Preserve any note/gloss Hong wrote.
3. **Dedupe:** for each term, check `data/vocab.json` by `id` (kebab-case slug) and by term. If it already exists, skip it (or, if Hong added a new sense/note, merge that in) — tell him which were skipped.
4. **Build an entry** for each *new* term using the exact schema (see below). If the list is large (10+), dispatch parallel subagents (one per ~15 terms) as done in the initial build, each writing a batch file, then merge.
5. **Append** the new entries to `data/vocab.json` (`entries` array), set `updated` to today, keep `learnCount: 0`, `retired: false`. Validate: `python3 -m json.tool data/vocab.json > /dev/null`.
6. **Commit + push** (`git add data/vocab.json && git commit -m "vocab: add …" && git push`). The site fetches `vocab.json`, so there's nothing to rebuild.
7. **Report:** X added, Y skipped as duplicates, any terms corrected (typos/mixed idioms).

## Entry schema
```json
{
  "id": "kebab-slug", "term": "…", "type": "noun|verb|adjective|phrasal verb|idiom|slang|phrase|distinction|pronunciation",
  "meanings": ["full sense(s), incl. figurative/slang, plus any note/gloss"],
  "forms": ["forms with stress marks, e.g. 'PROgress (n.) / proGRESS (v.)'"],
  "pronunciation": { "ipa": "/ˌkʌləˈreɪʃən/", "respell": "kull-er-AY-shun", "caps": "coloRAtion" },
  "examples": [
    { "plain": "natural spoken sentence", "notation": "marked: / pauses, CAPS stress, **bold** focus (one per group)" },
    { "plain": "second sentence, different context", "notation": "…" }
  ],
  "related": ["1–2 synonyms or collocations"],
  "register": "neutral|formal|casual|slang|technical|literary",
  "learnCount": 0, "retired": false, "notes": "user's original note or ''"
}
```
- `respell`: hyphenated syllables, stressed one in CAPS. `caps`: the term itself with the stressed syllable capitalized (shown in the daily push).
- Exactly **2** examples. Never invent vocab words on Hong's behalf.

## Quality bar
- Usage sentences must sound **naturally spoken**, not textbook. Target word used correctly, ideally as a focus word.
- Verify stress against `NOTATION_RULES.md` §4 (noun/verb rules, suffix rules).
- **Always populate `forms`** (with stress marks) for verbs, adjectives, and any word with variations — conjugations (preSIDE / preSIDES / preSIDED / preSIDing), plurals, comparatives, noun/verb stress pairs (PROgress / proGRESS). Only omit when a word genuinely has no meaningful variation. Hong specifically values this.
