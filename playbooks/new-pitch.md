# Playbook: new-pitch

**Goal:** Turn Hong's rough notes into a short pitch he practices out loud from anchors (not a full read-aloud script).

**Triggers:** "new pitch: <notes>", "make a pitch from this", "/new-pitch".

## Procedure
1. **Read** `reference/NOTATION_RULES.md` (key phrases use the notation).
2. Pick a kebab-case **slug** from the title; make sure `data/pitches/<slug>.json` doesn't exist.
3. **Write** `data/pitches/<slug>.json`:
   ```json
   {
     "title": "…", "rawNotes": "Hong's notes, verbatim",
     "script": {
       "topic": "one line", "hook": "one opening line",
       "points": [{ "idea": "short anchor, not a full sentence", "keywords": ["2–4 words"] }],
       "close": "one closing line",
       "keyPhrases": [{ "plain": "…", "notation": "marked: / pauses, CAPS stress, **bold** focus" }]
     },
     "practiceCount": 0, "created": "YYYY-MM-DD"
   }
   ```
   3–5 points, 2–4 key phrases. Keep Hong's ideas — don't add claims he didn't make.
4. **Append** the slug to `data/pitches/index.json` (the site reads this list).
5. **Validate** both files with `python3 -m json.tool`, then commit + push. Report the title and the Pitches tab link.

## Practice
The site's **Pitches** tab shows the anchors in big text with a timer. "Practiced ✓" counts live in the browser; "sync my vocab progress: <paste>" includes a `pitches` map → copy those counts into each pitch's `practiceCount`, commit + push.

> The repo is public — `rawNotes` is visible to anyone. Leave out anything private.
