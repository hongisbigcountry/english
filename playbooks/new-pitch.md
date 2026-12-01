# Playbook: new-pitch

**Goal:** Help Hong build a short pitch he speaks out loud. He usually writes pitches himself in the site's **Pitches** tab; Claude steps in when asked.

**Triggers:** "new pitch: <notes>", "organize my pitch <name>", "/new-pitch".

## File format — `data/pitches/<slug>.json`
```json
{ "title": "…", "scratch": "brain dump, verbatim", "script": "what he'll say", "practiceCount": 0, "created": "YYYY-MM-DD" }
```
- `script` is plain text: one line per paragraph, `- ` starts a bullet; notation optional (` / ` pause, `**focus**`, CAPS stress — see `reference/NOTATION_RULES.md`).
- The site lists every `*.json` in `data/pitches/` via the GitHub API — no index to update.

## Procedure
1. **New:** slug = kebab-case title (must not already exist). Put Hong's notes verbatim in `scratch`.
2. **Organize** (if asked): write `script` from `scratch` as speaking anchors — short hook, 3–5 bullets with keywords, a close; mark 2–4 key phrases with notation. Keep his ideas; don't add claims he didn't make.
3. **Validate** with `python3 -m json.tool`, commit + push. `git pull` first — Hong commits pitches from his phone.

## Practice counts
"Practiced ✓" is stored in the browser. A "sync my vocab progress: <paste>" export includes a `pitches` map → copy each count into that pitch's `practiceCount`, commit + push.

> The repo is public — anything in `scratch` is visible to anyone.
