# Data model (schema v1.1)

The formal definition is `schema/inference-timeline.schema.json`. This page explains intent and conventions. No layout is stored: renderers derive positions from dates, lanes and order.

## Top level

| Key | Purpose |
|---|---|
| `meta` | Title, `as_of`, thesis, notes, `extension_rules`, `renderer_hints` |
| `time` | `start`, `now`, `horizon`, and `scale_hint` (piecewise units per year, so recent years get more room) |
| `vocab` | Human-readable meanings for `kind`, `date_status`, `edge_type` and `prediction_status` |
| `families` | Groups of lanes, each answering one question (e.g. "How many bytes per weight?") |
| `lanes` | Lineages ordered top to bottom by `order` |
| `nodes` | Papers, models, products, events, critiques and frontier placeholders |
| `edges` | Typed influence, always from influence to descendant |
| `story` | Ordered narrated beats for the scroller or video |
| `predictions` | The ledger |
| `sources` | Everything cited, by id |

## Dates

Dates are partial ISO dates: `2026`, `2026-05`, `2026-05-18`, or a quarter `2026-Q4`.

- `date_precision`: `day | month | quarter | year | window | unknown`
- `date_status`: `confirmed` (from a source), `estimated` (approximate or inferred), `expected` (announced future date), `speculative` (no date; a window)
- `board_date`: a placement hint for speculative or undated nodes. It is **not a forecast**.
- `window: {from, to}`: the span drawn for speculative nodes.

## Node kinds

`paper`, `model`, `product`, `event`, `critique`, `expected` (announced, not shipped), `adjacent_possible` (buildable now by combining existing nodes; lists inputs in `combines`, with `why_now` and `catch`), `open_slot` (a placeholder for an unknown future entrant).

## Node fields added in v1.1

| Field | Meaning |
|---|---|
| `verified_on` | Last date someone checked the node against its sources. `null` means not rechecked. |
| `regions` | Optional ISO 3166-1 alpha-2 codes for where the work comes from, such as `["KR"]`. Names live in `vocab.region`. The site's Region filter lights up tagged nodes; untagged nodes are never assumed to belong anywhere. |
| `corrections[]` | Append-only log: `{on, field, was, now, source, note}` |
| `predictions[]` | Ids of predictions that reference this node |

Optional fields also used: `metrics[] {name, value, unit, basis}`, `supply_chain {avoids_hbm, memory}`, `caveat`, `caveat_sources`, `actors`. Renderers must ignore fields they don't know.

## Edge types

| Type | Reads as (descendant's view) |
|---|---|
| `builds_on` | directly extends the source |
| `combines` | merges the source's lineage into one model or product |
| `enables` | was made possible by the source |
| `runs_on` | is deployed on the source |
| `critiques` | disputes the source |
| `acquires` | ownership change |
| `would_combine` | the source is an input to an adjacent-possible node |
| `realizes` | a real node that fulfils (fully or partly) an open slot or adjacent-possible node |

Because every edge points from influence to descendant, a node's incoming edges are its influences and its outgoing edges are its descendants, whatever the type.

## Story beats

`{id, title, window {from,to}, focus_nodes[], focus_edges[], narration, duration_s}`. Edges between two focus nodes are highlighted automatically, so `focus_edges` lists only the edges you want to call out beyond those.
