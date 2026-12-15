# Architecture

```
data/*.json ──▶ scripts/check_timeline.py (CI on every PR) ──▶ main
     │                                                 │
     └──────────── GitHub Pages build ◀────────────────┘
                     _site/index.html + _site/data/*.json
```

## Why the data lives in git

The ledger's core rule is that history is never edited away. Git gives every change a reviewer, a diff and a permanent record. `check_timeline.py` compares each PR with `main` and rejects deleted ids, edits to frozen predictions, and removed corrections.

The alternative was a hosted database with an edit form. It would make additions easier, but it overwrites rows in place and has no review step. The site's **Add & export** tab keeps most of that convenience: it validates input, previews the change on the timeline, and exports JSON for a PR.

## Renderer (`site/index.html`)

- A single file with no build step and no framework. It fetches `data/inference-timeline.json` relative to itself.
- Time scale: piecewise linear from `time.scale_hint`.
- Layout: each lane packs node labels into sub-rows, so close-together dates never overlap.
- Highlighting: clicking a node computes the full ancestor and descendant sets over all edges. Direct and indirect links are both lit; everything else is dimmed.
- Hash routes: `#timeline`, `#story`, `#story-N`, `#predictions`, `#add`.
- Video hook: `window.inferenceTimeline.goToBeat(i)` and `beats()`, for headless capture (e.g. Playwright stepping each beat for `duration_s`).
- Staged edits are kept in the viewer's `localStorage` only. Nothing is written back to the server.

## Deployment

- **GitHub Pages:** `.github/workflows/pages.yml` copies `site/index.html` and the data and schema into `_site/` on every push to `main`. In repo settings, set Pages → Source → GitHub Actions.
- **Claude artifact:** the same three files are published as a hosted page, with the same relative layout.

## Versioning

`schema_version` in the data follows the schema. A breaking change gets a migration script in `scripts/migrations/` and an entry in `CHANGELOG.md`.
