# Playbook: log-feedback

**Goal:** Capture Hong's own observations about what to improve, into a durable archive.

**Triggers:** "log feedback", "note to self", "add to my feedback", "/log-feedback", or Hong stating something he wants to practice more ("I keep messing up BET vs BAT").

## Procedure
1. **Read** `data/feedback.json`.
2. Take Hong's note. **Infer a tag** from: `pronunciation, stress, pausing, focus, short-a-e, vocab, grammar, fluency, other` (ask only if truly ambiguous).
3. **Append** an item:
   ```json
   { "id": "fb-<timestamp>", "note": "<his note>", "tag": "<tag>", "status": "open", "created": "<ISO date>" }
   ```
   to the `items` array; set `updated` to today. **Save** `data/feedback.json`.
4. **Confirm** briefly: what was logged and under which tag.

## Related actions
- **"show my feedback"** → list open items (optionally by tag). 
- **"resolve …" / "I've improved on …"** → set that item's `status` to `resolved`.
- **Sync from the app:** Hong can capture notes in `practice/feedback-log.html`; pasting its export with **"sync my feedback log: <json>"** merges those items into `data/feedback.json`.

## Tie-in
When running **rhythm-build** or **ae-pronounce**, if Hong repeatedly misses something, proactively offer to log it here so it resurfaces later.
