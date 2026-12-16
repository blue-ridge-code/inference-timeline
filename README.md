# How inference gets cheaper

**Live site:** https://blue-ridge-code.github.io/inference-timeline/

An interactive, source-backed timeline of how AI inference got cheaper from 2017 to today, with a ledger of falsifiable predictions about what comes next. Each prediction is scored as reality arrives.

**Thesis.** At decode, memory traffic limits inference more than arithmetic does. So every lineage on the map does one of two things:
- **Moves fewer bytes:** sparse attention, KV-cache compression, low-bit and ternary weights, mixture of experts, speculative and diffusion decoding.
- **Moves memory off HBM and advanced packaging**, the tightest parts of the supply chain: SRAM-first chips, LPDDR accelerators, weights etched into silicon, a domestic Chinese stack.

These toolkits are now converging inside single models and products.

> **Scope note.** The thesis applies to decode at small batch sizes. Prefill and large-batch serving are compute-bound. Not every lineage targets the same bottleneck, and the map says which one each targets.

## What's in it

| View | What it shows |
|---|---|
| **Timeline** | 17 lanes in 6 families run left to right from 2017 to a 2027–28 frontier, under a date axis that stays in view. Click a lane name to expand it into cards that describe each node. Click a node to highlight its influences (incoming edges, any lane) and its descendants. The detail panel shows the summary, metrics labelled as vendor or author claims, caveats, corrections and sources. |
| **Story** | Seven narrated beats. Each pans to its time window, highlights its focus nodes and edges, and dims the rest. Beats have URLs (`#story-1` … `#story-7`) and suggested durations, so the same beats can drive a video. |
| **Predictions** | Falsifiable claims linked to frontier nodes, with a scorecard of confirmed, partial and refuted predictions over time. |
| **Add & export** | Forms for nodes, edges, lanes, sources, corrections, new predictions and resolutions. Changes show on the timeline at once and export as JSON for a pull request. |

## Honesty rules

1. **Dated history and the frontier look different.** Everything after today sits on a hatched background. Adjacent-possible ideas and open slots are drawn dashed, with window bars. Their positions are placeholders, not forecasts.
2. **No invented probabilities.** A prediction shows a likelihood only if it cites an authoritative source for it.
3. **Claims are labelled.** Every metric carries its basis: `vendor claim`, `authors' claim`, `reported` or `measured`.
4. **History isn't edited away.** Ids are permanent. Corrections are appended to the node's log. Predictions are frozen once merged. When reality arrives, a new node and a `realizes` edge are added; nothing is deleted.

CI enforces rules 2 and 4. See [docs/editorial-standards.md](docs/editorial-standards.md) and [docs/predictions.md](docs/predictions.md).

## Repository layout

| Path | Purpose |
|---|---|
| `data/inference-timeline.json` | **Source of truth**: nodes, edges, lanes, story beats, predictions, sources |
| `schema/inference-timeline.schema.json` | JSON Schema v1.1 |
| `site/index.html` | Self-contained renderer; reads `data/` by relative path; holds no content |
| `scripts/check_timeline.py` | Checks the schema and every reference, and compares with the base branch to protect locked history |
| `scripts/migrations/` | Scripts that produced each schema version, kept as a record |
| `docs/data-model.md` · `predictions.md` · `architecture.md` · `editorial-standards.md` | How the data works and the rules for changing it |
| `docs/PROJECT.md` · `docs/decisions.md` · `docs/TONE.md` | Project scope, decision log, voice |
| `AGENTS.md`, `docs/agents/`, `.agents/skills/` | Rules and skills for AI agents working here (from [vscode-template](https://github.com/blue-ridge-code/vscode-template)) |
| `.github/workflows/` | `timeline-data.yml` (data CI), `pages.yml` (site deploy), plus template integrity checks |

## Run it locally

```bash
pip install jsonschema
python scripts/check_timeline.py
mkdir -p _site/data && cp site/index.html _site/ && cp data/*.json schema/*.json _site/data/
python -m http.server -d _site 8000     # open http://localhost:8000
```

## Contributing

Corrections, new sources and new nodes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). In short:
1. Edit `data/inference-timeline.json`, or use the site's **Add & export** tab and paste its output.
2. Run `python scripts/check_timeline.py`.
3. Open a pull request that cites a source for every dated claim.

New predictions need the maintainer's approval, because they can't be edited once merged.

Use the issue forms to propose a node, report a correction, or submit evidence that resolves a prediction.

## Working on this repo with AI agents

Agents follow [`AGENTS.md`](AGENTS.md). Project scope is in [`docs/PROJECT.md`](docs/PROJECT.md) (status: operational), decisions in [`docs/decisions.md`](docs/decisions.md), and voice in [`docs/TONE.md`](docs/TONE.md). The roadmap is the `wayfinder:map` issue.

## Status

- Data as of **2026-12-15**: 80 nodes, 72 edges, 9 open predictions, 85 sources. The first check-by date is 2027-12-31.
- Items dated after mid-2026 were rechecked against sources on 2026-12-15. The UI marks nodes that weren't rechecked.
- Model-architecture lineage builds on [Sebastian Raschka's LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/).

History: [CHANGELOG.md](CHANGELOG.md). License: [MIT](LICENSE).
