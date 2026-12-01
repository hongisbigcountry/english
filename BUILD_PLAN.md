# Build plan: daily vocab push + practice site (no model in the daily loop)

Agreed with Hong on 2026-11-30. Hand this to Claude Code, run from this folder.

## Goal
- Every day at 8:00am Pacific, Hong's phone gets a push with 10 vocab words to practice through the day.
- Same selection rules as `playbooks/review-vocab.md`, doubled: 1 word = highest `learnCount` among non-retired (random tie-break), 9 random from the rest.
- **No model runs in the daily loop.** A model is used only when adding vocab (and when creating a pitch, phase 2).
- Tapping the push opens a phone-friendly page with the full entry for each of today's words.

## Architecture
- **Repo:** this folder becomes a **public** GitHub repo (Hong OK'd public). Name suggestion: `english-practice`.
  - Before the first push, decide whether `data/feedback.json` and `PROJECT_SPEC.md` should be public; if not, add them to `.gitignore`.
- **Daily job:** GitHub Actions workflow `.github/workflows/daily-vocab.yml`
  - cron: run at both `0 15 * * *` and `0 16 * * *` UTC. The script only acts when it's 8am in `America/Los_Angeles` (handles daylight saving time); also allow `workflow_dispatch` for manual tests.
  - Runs `scripts/pick_daily.py` (stdlib only):
    1. load `data/vocab.json`, pick 10 by the rules above (fewer if the pool is smaller);
    2. increment `learnCount` by 1 for each (counts go up at send time, by design);
    3. write `data/today.json` = { date, ids[], milestones[] } (milestones = words that just hit 5/10/15/20);
    4. commit + push `data/vocab.json` and `data/today.json` (bot commit);
    5. POST to ntfy: `https://ntfy.sh/$NTFY_TOPIC`, title "Today's 10 words", body = the 10 terms with stress caps (e.g. `colorAtion`), plus a "🎯 hit 5: X — retire or keep?" line if there are milestones; header `Click:` = the Pages URL.
  - `NTFY_TOPIC` = a long random string stored as a repo **secret** (the topic name is effectively the password).
- **Site:** GitHub Pages serving `site/` (or `/docs`), plain HTML/JS, no build step.
  - **Today** tab: reads `data/today.json` + `data/vocab.json`, shows the full entry per word (see schema). 🔊 button uses browser `speechSynthesis` (free, no model).
  - **Flashcards** tab: port of `practice/flashcards.html`, but load `data/vocab.json` via fetch instead of the embedded `const VOCAB` (keep localStorage progress as is).
  - Must look good on iPhone Safari.

## Vocab entry schema (additions)
Keep existing fields (`id, term, type, meanings, forms, usage, learnCount, retired, notes`). Add:
- `pronunciation`: { `ipa`: "/ˌkʌləˈreɪʃən/", `respell`: "kull-er-AY-shun" } (respelling: hyphenated syllables, stressed one in CAPS)
- `examples`: exactly **2** natural sentences, each { `plain`, `notation` } using `reference/NOTATION_RULES.md` (` / ` pause, CAPitalized stressed syllable, **bold** focus word). Existing `usage` becomes examples[0].
- `related`: 1–2 synonyms or common collocations
- `register`: e.g. neutral / formal / casual / slang
Rules from Hong: always include `forms` with stress marks; never invent new vocab words on his behalf.

## One-time backfill (model pass)
All 99 existing entries lack `pronunciation`, a second example, `related`, `register`. Fill them in batches; keep existing meanings/forms/usage unless clearly wrong. Validate JSON after.

## Ongoing (model moments only)
- **"add vocab" + list:** follow `playbooks/add-vocab.md` with the new schema, then commit + push. (Step 6 "rebuild flashcards.html" is replaced by: site fetches vocab.json, so nothing to rebuild.)
- **"retire X" / "keep X":** edit the entry, commit + push.
- Update `playbooks/add-vocab.md`, `review-vocab.md` and `README.md` to match.

## Hong's setup steps
1. Install the **ntfy** app on iPhone, subscribe to the topic name (Claude Code will tell him the value).
2. That's it.

## Done when
- Manual `workflow_dispatch` run → push arrives on Hong's phone with 10 words, tap opens the Today page with full entries, and `vocab.json` counts went up by 1 for those 10.
- Scheduled run fires the next morning at 8:00 Pacific.

## Phase 2 (later): Pitches
- `data/pitches/<slug>.json`: { title, rawNotes, script: { topic, hook, points[{ idea, keywords[] }], close, keyPhrases[{plain, notation}] }, practiceCount, created }.
- Script is created by a model when Hong drops his notes in ("new pitch: ..."), saved, pushed. Not a full read-aloud script — anchors only.
- Site gets a **Pitches** tab: archive list + practice view (bullets only, big text, optional timer). No model at practice time.
