# Playbook: review-vocab

**Goal:** Give Hong a set of words to re-practice, driven by learn count.

**Triggers:** "review vocab", "give me 5 to review", "/review-vocab", "let's practice vocab".

**Default N:** 5 (Hong can ask for more/fewer).

> **Daily push (automatic, no model):** every day at 8:00am Pacific, `.github/workflows/daily-vocab.yml` runs `scripts/pick_daily.py` — same rules with N=10 — bumps those counts, writes `data/today.json`, and sends an ntfy push linking to the site's **Today** tab. Milestones reached there show up in the push; Hong replies "retire X" / "keep X" → edit the entry, commit + push.

## Selection logic (no dates — learn-count driven)
1. **Read** `data/vocab.json`. Pool = entries where `retired: false`.
2. **At least one** word = the current **highest `learnCount`** in the pool (ties → pick randomly among them). This keeps pushing the most-practiced word toward its next milestone.
3. **The rest** (N−1) = **randomly** selected from the remaining pool.
4. Milestones are **5 → 10 → 15 → 20**. When a word's count reaches one, ask Hong: **retire it** (`retired: true`) or **keep going** to the next milestone.

## Session flow
Default is **present directly — do NOT quiz Hong.** For each selected word, immediately give:
1. **Term** + type.
2. **Stress** (which syllable, per the rules).
3. **Meaning(s)** and **forms**.
4. Both **example sentences in notation** (render `/`, CAPS, **focus**) + the plain version. Invite him to read it aloud.
5. Mark it practiced → **increment `learnCount` by 1**. If it hits a milestone (5/10/15/20), offer retire/continue.
6. After the set, **save `data/vocab.json`** (update counts + `updated`), then commit + push.

> Only quiz him first if he explicitly asks to be tested (e.g. "quiz me"). Otherwise just present the info — that's what "review" means here.

## Alternative: the app
Hong can also practice in the site's **Flashcards** tab (tracks counts in the browser). To pull that progress back into the canonical file, he pastes the app's export and says **"sync my vocab progress: <json>"** → Claude updates each entry's `learnCount`/`retired` in `data/vocab.json`, then commits + pushes.
