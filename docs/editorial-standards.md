# Editorial standards

## Sourcing
- Every node that isn't speculative cites at least one source. Prefer papers, vendor announcements, filings and model cards over aggregators.
- Secondary write-ups are fine for dates and context. Numbers should trace to a primary source.
- When sources disagree on a date, use the earliest public release and explain in a `corrections` note or `caveat`.

## Metrics
- Every metric has a `basis`: `vendor claim`, `authors' claim`, `reported` (independent) or `measured` (reproduced).
- Don't compare metrics across nodes unless the baselines match.

## Verification
- `verified_on` records the last check against sources. Re-verify anything less than six months old before relying on it in a story beat.
- A correction updates the field and appends a `corrections` entry with its source.

## Frontier
- Adjacent-possible nodes and open slots are drawn as placeholders. Their `board_date` is a layout hint, not a forecast.
- If a frontier idea turns out to be already true when it's written, record a `realizes` edge from the existing node and make the prediction about what is still open.

## Probability
- No probabilities unless an authoritative source supplies them, cited as a source id.
