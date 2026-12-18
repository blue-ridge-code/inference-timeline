# Prediction ledger

A prediction is a claim about what will happen, made on a known date, with criteria that someone else could check. It is separate from the frontier node it's about. An adjacent-possible node says "this is buildable now"; a prediction says "someone will ship it by a given date". One node can have several predictions.

## Shape

```json
{
  "id": "p-example",
  "claim": "One sentence, specific enough to be wrong.",
  "made_on": "2026-12-15",
  "author": "Paul",
  "drafted_by": "Claude",
  "nodes": ["ap-example", "input-node"],
  "criteria": [{"id": "c1", "text": "A checkable condition.", "met": null}],
  "check_by": "2028-12-31",
  "status": "open",
  "resolved_on": null,
  "resolution_note": null,
  "evidence": [],
  "supersedes": null,
  "likelihood": null
}
```

## Writing one

- Give every criterion a `measure`: the exact evidence that counts, and how to compute it where a number is involved.
- Add a `resolution_rule` that maps criterion results to confirmed, partial or refuted.
- Set `check_by` to when you expect the event, and put the reasons in `rationale`. It is a judgement from cited facts, not a probability.

- Every criterion must be observable by an outsider: shipped or not, a number above a threshold, a named customer.
- Avoid near-certain claims. "Something new will appear" pads the scorecard and teaches nothing.
- Name the baseline. "1.5x faster than FP4 on the same card" is checkable; "much faster" is not.
- `likelihood` stays `null` unless an authoritative external forecast supplies a number. In that case, cite it as a `source` id. Never assign it yourself.

## Freezing

Once merged, `claim`, the `criteria` text, `made_on`, `author` and `check_by` are frozen, and CI rejects any change to them. To change your mind, add a new prediction with `supersedes: "<old id>"` and set the old one to `withdrawn` with a `resolution_note`.

## Resolving

| Status | When |
|---|---|
| `confirmed` | Every criterion is `met: true` by `check_by` |
| `partial` | Some criteria met by `check_by` |
| `refuted` | `check_by` passed with a key criterion unmet, or a criterion became impossible |
| `withdrawn` | Retracted or superseded; not scored |

To resolve one:

1. Set each criterion's `met` and, ideally, its own `evidence`.
2. Set `status`, `resolved_on`, `resolution_note`, and `evidence` (source ids).
3. If a real node fulfils a frontier node, add that node and a `realizes` edge to the placeholder. Never delete the placeholder.

The scorecard reports the hit rate as (confirmed + ½ partial) / resolved. Withdrawn predictions are excluded and still shown.
