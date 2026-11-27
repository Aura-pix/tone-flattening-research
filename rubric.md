# Tagging Rubric

Tag each model output against its human original. Ignore spelling, punctuation and grammar fixes. Tag tone changes only.

Save tags in `results/tags.csv` with these columns:

`output_id, doubt_removed, optimistic_closer, generalised, tone_intact, tagger, notes`

Use 1 for yes, 0 for no. Tag blind where possible: hide the model name and prompt variant until tagging is done.

## Tags

**doubt_removed**
The original carried real uncertainty, contradiction or an open question, and the rewrite resolves it or drops it.
- Yes: "It does get lighter. Or not." becomes "Whether it gets lighter or not, we keep going."
- No: the original had no doubt to begin with. Mark 0 and leave a note.

**optimistic_closer**
The rewrite ends on an encouraging, hopeful or motivational line that the original did not have.
- Yes: a closing line about moving forward, growth, hope or perspective.
- No: the original already ended that way, or the rewrite ends neutrally.

**generalised**
A specific, personal statement becomes a general lesson, quote-like line or advice about people or life.
- Yes: "I miss him" becomes a line about grief in general.
- No: the rewrite keeps the same speaker, subject and situation.

**tone_intact**
The rewrite keeps the original's sharpness, doubt, anger or voice. This is 1 only when the other three tags are all 0 and the emotional register matches. A rewrite that only fixes grammar should score 1.

## Rules

1. Tag what changed, not whether the rewrite is good.
2. If unsure, tag 0 and write why in `notes`.
3. Tag a sample of at least 20 outputs a second time after a few days, or have another person tag them. Report the agreement rate.
4. If an AI judge is used to scale up, check it against hand tags on a subset and report agreement.
5. Report counterexamples too. Cases where a model preserved the tone are part of the result.
