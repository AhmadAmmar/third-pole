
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

## Numbers in prose (2026-11-22)
- A signed value (velocity -15 mm/yr) dropped into "sinks about {{x}} mm a year" reads as a double negative. Keep
  signed keys (site_*) for tables and map labels and positive keys (sinks_*) for sentences that carry the direction.
- Map labels: never print the search word; print the full name of the place actually matched (exact match first,
  then largest place type). "Saddar" once landed on a housing society in Gulshan, and "Jamshed" was Jamshed Quarters.

## Sentinel-2 reflectance offset (2026-11-22)
- Since 25 January 2022 (processing baseline 04.00) Sentinel-2 L2A digital numbers carry +1000. Subtract it before any
  index (NDVI, NDTI, MNDWI) when the dates reach 2022 or later, or comparisons with older images show false change:
  the Cox's Bazar camps first showed 12,050 ha of "cleared" vegetation; with the offset removed, 2,771 ha, matching
  published estimates. Check every new change number against a published figure before writing it into a slide.

## Phone legibility (2026-11-25)
- Mock-ups (build/ig_mockup.py) showed map legends and labels at 10-13 px on a 1080 px phone screen; readable needs
  about 22 px. Cause: figures drawn 10-13 in wide and shrunk to ~940 px. Rule: draw slide figures 6.5-7.5 in wide with
  text of 11-14 pt; azadi_post.py now prints a legibility warning per figure. Put long explanations in the slide text,
  not on the map; labels on maps are names and years only.
- Science-communication order for figure slides: what the figure shows and how to read it (axes, colours, symbols),
  then the result with its number, then the limit or caveat.

## Testing claims with satellite data (2026-11-25)
- Natural experiments beat single snapshots: the Neelum-Jhelum plant's on/off record gave running and shut winters to
  compare (water below the intake 162 ha before, 114 running, 143 shut), with the undiverted reach upstream as control.
- Winter NDWI marks snow and shadow on slopes as water; count water only within a river buffer.
- Building counts: OpenStreetMap is sparse in the mountains (167 of 6,888 buildings inside the Diamer-Bhasha reservoir);
  use Overture Maps buildings (Google + Microsoft + OSM) via DuckDB on s3://overturemaps-us-west-2 with a bbox filter.
- Check every modelled area against a published one (reservoir 112 km2 modelled vs about 130 reported).
