# Playbook: review-vocab

**Goal:** Give Hong a set of words to re-practice, driven by learn count.

**Triggers:** "review vocab", "give me 5 to review", "/review-vocab", "let's practice vocab".

**Default N:** 5 (Hong can ask for more/fewer).

> **Daily push (automatic, no model):** every day at 8:00am Pacific, `.github/workflows/daily-vocab.yml` runs `scripts/pick_daily.py` — same rules with N=10 — bumps those counts, writes `data/today.json`, and sends an ntfy push linking to the site's **Today** tab. Words that reach 7 are auto-retired and listed in the push.

## Selection logic (no dates — learn-count driven)
1. **Read** `data/vocab.json`. Pool = entries where `retired: false` (and `learnCount < 7`).
2. **At least one** word = the current **highest `learnCount`** in the pool (ties → pick randomly among them). This keeps pushing the most-practiced word toward 7 (auto-retire).
3. **The rest** (N−1) = **randomly** selected from the remaining pool.
4. **Auto-retire at 7:** when a word's count reaches 7, set `retired: true` (same rule as the daily push). Hong can retire earlier or un-retire on request.

## Session flow
Default is **present directly — do NOT quiz Hong.** For each selected word, immediately give:
1. **Term** + type.
2. **Stress** (which syllable, per the rules).
3. **Meaning(s)** and **forms**.
4. Both **example sentences in notation** (render `/`, CAPS, **focus**) + the plain version. Invite him to read it aloud.
5. Mark it practiced → **increment `learnCount` by 1**; if it reaches 7, retire it and tell Hong.
6. After the set, **save `data/vocab.json`** (update counts + `updated`), then commit + push.

> Only quiz him first if he explicitly asks to be tested (e.g. "quiz me"). Otherwise just present the info — that's what "review" means here.
