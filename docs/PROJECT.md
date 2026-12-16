# Project: How inference gets cheaper (inference-timeline)

> **Status: operational**
> Lifecycle: `kickoff-pending` -> `planning-active` -> `implementation-ready` -> `operational`
> (see [docs/agents/lifecycle.md](agents/lifecycle.md)).

## Mission

An interactive, source-backed history and possible future of AI inference cost. The thesis
is that at decode, memory traffic limits inference more than arithmetic does. Every lineage
on the map either moves fewer bytes or moves memory off HBM and advanced packaging, and
these toolkits are converging. The site shows lineages as lanes over time, with typed
influence edges and a narrated story mode. A prediction ledger records falsifiable claims
about the frontier and scores them as reality arrives. History is never edited away.

## Project type

mixed — research (sourced timeline data and predictions) plus software (a static renderer
and a validation script).

## Project shape

- Scale band: **2-5** work areas: `data/` (with `schema/`), `site/`, `scripts/`, and the
  project docs under `docs/`.
- Sources: 85 cited sources as of 2026-12-15, growing with each node. They are stored as
  structured records in the data file, not as source documents in the repo.
- Session horizon: **multi-session**. The data is updated as events happen, and
  predictions resolve between 2027-12-31 and 2028-12-31.

## Stakeholders and audience

- Owner and approver: Paul (`blue-ridge-code`). He approves every new prediction and any
  external-facing change.
- Audience: technically literate readers who follow AI infrastructure, such as engineers,
  analysts and investors. They know what a GPU is, but not necessarily what MLA or LPDDR
  are.
- Future contributors submit through pull requests and issues. See
  [CONTRIBUTING.md](../CONTRIBUTING.md).

## Definition of done

This project has no final end state; it is a living record. It succeeds when:

1. Each dated node cites a source, and its `verified_on` date is less than six months old
   whenever it is used in a story beat.
2. Every prediction is resolved on or soon after its `check_by` date, with evidence, and
   the scorecard shows the result.
3. New items can be added by editing data only. CI rejects deleted ids and edits to frozen
   predictions.
4. The site is publicly reachable on GitHub Pages and works on desktop and phone.

## Hard constraints

- License: MIT for all code and data ([LICENSE](../LICENSE)).
- No invented probabilities. A likelihood is allowed only with an authoritative source
  ([docs/editorial-standards.md](editorial-standards.md)).
- Frontier positions are placeholders, not forecasts, and must look different from dated
  history.
- The repository is public, so nothing private, licensed-for-personal-use, or secret goes
  in it.

## Autonomy level

Template default (AGENTS.md "Human gates"), plus one project-specific gate: **committing a
new prediction** needs Paul's approval, because predictions are frozen once merged. Agents
may draft predictions and resolutions. Resolving an existing prediction follows the normal
pull-request review.

## Lifecycle phase

- `kickoff-pending`: 2026-12-15, created from `blue-ridge-code/vscode-template`.
- `planning-active`: 2026-12-15 (kickoff). Scope and design were settled earlier in the
  Claude conversation that produced schema v1.1.
- `implementation-ready`: 2026-12-15, approved by Paul. His build request said: "Start
  by proposing the extended schema … and the site architecture, then build."
- `operational`: 2026-12-15. The site is published as a Claude artifact, and on GitHub Pages
  at https://blue-ridge-code.github.io/inference-timeline/ since 2026-12-15.

## Architecture / areas of concern

| Area | Contents | Boundary |
|---|---|---|
| `data/` | `inference-timeline.json`, the only source of truth | Content changes happen here only |
| `schema/` | JSON Schema v1.1 | Change only with a migration in `scripts/migrations/` and a CHANGELOG entry |
| `site/` | `index.html`, a self-contained renderer with no build step | Holds no content; reads `data/` by relative path |
| `scripts/` | `check_timeline.py` (validation, CI) and `migrations/` | Zero runtime deps beyond `jsonschema` |
| `docs/` | Project docs: `data-model.md`, `predictions.md`, `architecture.md`, `editorial-standards.md` | Template agent docs stay under `docs/agents/` |

Detail: [docs/architecture.md](architecture.md).

## Activated layers

| Layer | Decision | Reason |
|---|---|---|
| Tracker | **Active: GitHub Issues** | Multi-session work with dated checkpoints (prediction check-by dates) |
| External tools | **Active: GitHub connector / Actions** | CI validation and Pages deployment |
| Wiki | Not activated | Sources are structured records in the data file, not a document corpus |
| Intake | Not activated | No regular phone, chat or email drops. Additions arrive as issues or PRs. |
| `ontology-agent` | Not activated | 2-5 work areas and one data file; the data is already a typed graph |

## Skills installed

- Installed now (planning phase): `wayfinder`, `grilling` (recorded in `skills-lock.json`).
- Checked in from the template: `human-review-queue` (runtime not deployed),
  `language-persona`, `documentation-audit`, `project-gap-analyzer`, `gauntlet-loop`.
- Selected; installs at the first session boundary: `handoff`.
- Selected; installs on demand: `code-review`, `diagnosing-bugs`, both for renderer work.
- `human-review-queue` is the likely tool for the prediction-approval gate if PR review
  proves too coarse.

## Tracker

GitHub Issues on `blue-ridge-code/inference-timeline`. A `wayfinder:map` issue anchors the
roadmap.
