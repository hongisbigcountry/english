# English Daily Speaking Practice

Vocabulary + speaking drills built around one **notation engine** (pausing · word stress · focus words).

- **Site:** https://hongisbigcountry.github.io/english/ — **Today** (the day's 10 words) · **Pitches** · **Browse** · **Sync**
- **Daily push:** 8:00am Pacific, ntfy notification with 10 words; tap it to open Today. No model runs in the daily loop.

## Layout

```
data/vocab.json            ★ Source of truth: vocab entries (schema in playbooks/add-vocab.md)
data/today.json            Today's pick (written by the daily job)
data/pitches/              Pitches (<slug>.json: title, scratch, script) — write them in the Pitches tab
scripts/pick_daily.py      Daily pick: 1 highest-learnCount word + 9 random, bumps counts
.github/workflows/         daily-vocab.yml — cron + ntfy push (secret: NTFY_TOPIC)
site/index.html            GitHub Pages practice site (plain HTML/JS, loads data/*.json)
reference/NOTATION_RULES.md ★ Canonical rules: pausing, word stress, focus words
reference/                 prosody-augmentation.md, ae-sound-bank.md
practice/feedback-log.html Local feedback note-taker
playbooks/                 How each skill runs (Claude follows these)
```

`data/feedback.json` and `PROJECT_SPEC.md` are local-only (git-ignored).

## The notation
- ` / ` = **pause** · `CAPitalized` syllable = **word stress** · **bold** = **focus word** of the group
- Example: `I / colLECT **MONey** / EVery SINGle **DAY**.` — full rules in `reference/NOTATION_RULES.md`.

## Commands (say these to Claude)

| Say this | What happens |
|---|---|
| **"add vocab"** + list | Full entries (pronunciation, forms, 2 notated examples…) added to `vocab.json`, committed + pushed |
| **"new pitch:"** + notes | Claude organizes your notes into a script in `data/pitches/` (or write it yourself in the Pitches tab) |
| **"retire X"** / **"keep X"** | Answer a milestone (5 → 10 → 15 → 20) from the push; committed + pushed |
| **"review vocab"** | Words to re-practice in chat — highest learn-count word + random others |
| **"rhythm read"** + article | Article marked with pauses/stress/focus to read aloud |
| **"rhythm build"** / "stress quiz" | You mark plain sentences; Claude course-corrects |
| **"ae drill"** | Short-A vs short-E sentences |
| **"log feedback"** + note | Saves a tagged note to `feedback.json` |

## Progress
- `learnCount` goes up by 1 for each word **when the daily push is sent**.
- **Pitches tab:** + New pitch → title, scratch (brain dump), script (what you'll say). Drafts auto-save on the device; **Save to GitHub** opens a pre-filled GitHub page — tap *Commit changes*. Needs you logged in to github.com.
- Browse rep/retire buttons and pitch practice counts are saved in the browser; to fold them back, copy from the **Sync** tab and say *"sync my vocab progress: &lt;paste&gt;"*.
