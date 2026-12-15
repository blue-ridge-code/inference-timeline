# Contributing

All content lives in `data/inference-timeline.json`. The renderer in `site/` never needs to change to add content.

## Workflow

1. Branch from `main`.
2. Edit the JSON directly, or use the live site's **Add & export** tab, then **Copy JSON** and paste it over the file.
3. Run `python scripts/check_timeline.py`, then compare against `main`: `git show main:data/inference-timeline.json > prev.json` and `python scripts/check_timeline.py data/inference-timeline.json schema/inference-timeline.schema.json prev.json`.
4. Open a PR using the template. CI runs the same check against `main`.

## Adding things

| To add | Do this |
|---|---|
| A node | Give it a new kebab-case `id`, plus a `lane`, `date` with `date_precision` and `date_status`, `kind`, `summary` and at least one `sources` id. Set `verified_on` to the date you checked it. |
| Earlier or later history | Add nodes before `time.start` or after `time.horizon`, then widen those fields. Lanes are open at both ends. |
| A lineage | Append a lane with a `family` and an `order`. Use a decimal `order` to insert between existing lanes. |
| Influence | Add an edge `{id: "<from>--<type>--<to>", from, to, type}`. Edges point **from influence to descendant**. |
| A source | Append to `sources` with an `https` URL. Primary sources (papers, vendor posts, filings) are preferred over aggregators. |
| A correction | Change the field **and** append `{on, field, was, now, source, note}` to the node's `corrections`. |
| A prediction | See [docs/predictions.md](docs/predictions.md). |

## Hard rules (CI-enforced)

- Node, prediction and edge ids are permanent. Never delete or rename one.
- A committed prediction's `claim`, `criteria` text, `made_on`, `author` and `check_by` never change.
- A resolved prediction's status never changes.
- `corrections` logs only grow.
- Every reference (lane, family, source, node, edge, prediction) must resolve.
- `likelihood` is allowed only with a `source` id.

## Soft rules (reviewer-enforced)

- Label every metric's `basis`.
- Put caveats in `caveat`, not in `summary`.
- Keep labels around 30 characters.
- Prefer `estimated` with a `caveat` over a confident wrong date.
