
## azadi posts: wording and editing (2026-11-21)
- Vague or figurative phrases ("stillest weeks", "recently", "long burned later", "free or cheap for decades",
  "mid-June") were rejected by the reader. Root fix: build/azadi_post.py runs a vague-word check on every build and
  prints each hit by slide; replace it with its number, date, place or mechanism, or allow it in slides.tex with
  "% allow: word" when the word is already quantified in the same sentence.
- A p-value is not "the chance the result is due to chance". Write: "if there were no effect, a difference this size
  would still appear in about X% of such comparisons".
- Do not claim an effect the test did not find (the 2009 laws: no significant step, so "the laws now prevent an earlier
  harvest", not "the laws moved the harvest").
- Every iteration of slides.tex is kept: history/<time>.tex and a diff in CHANGES.md, written on each build.
- Editing tooling: GNU sed treats \u, \n in replacements specially and Git Bash heredocs can collapse backslashes;
  edit .tex and Python strings containing backslashes with a proper editor (or a script file), not sed.
