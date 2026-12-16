# Changelog

## Unreleased

### Data
- Added the **Latent prediction** family with two lanes, *JEPA models* and *Representation convergence*. 16 nodes run from LeCun's 2022 JEPA proposal to the 2026 Platonic Representation Theorem and its two November 2026 critiques. Also 17 edges, including links into the core and diffusion lanes, and 18 sources. No predictions were added.

### Site
- Families without a built-in colour now get one from a fallback palette, so adding a family needs no code change.

## 1.1 (2026-12-15)

### Schema
- Added the `predictions` collection: frozen claims, per-criterion results, `supersedes`, and `likelihood` (only with a source).
- Added node fields `verified_on`, `corrections[]` and `predictions[]`.
- Partial dates now accept quarters (`2026-Q4`).
- Added story `duration_s` for video renders.

### Data
- Converted the 6 adjacent-possible nodes and 3 open slots into 9 predictions with concrete criteria.
- Filled in missing sources for MXFP4/NVFP4 hardware and Ascend 910B. Dated BitCPM-CANN (2026-05) and Trainium3SR (2026-12-01).
- Rechecked items dated after mid-2026. Corrected DeepInfer (2026-10-20), OpenEuroLLM Prelude (2026-12-03), Mistral Large 4 (2026-10-06 preview), the Qualcomm AI200 date and scope, the Kolibri and Olala makers, the Olala attention type, and the Taalas HC2 timing.
- New nodes: Nvidia–Groq license deal, AMD's completed acquisition of Taalas, and Qualcomm AI250.
- New edges: DFlash → DSpark, DSpark → DeepInfer, MLA → DeepInfer, a `realizes` edge from Trainium3SR to the prefill/decode split (partial), and DFlash and BitCPM as inputs to frontier nodes.
- Re-based the ternary-on-LPDDR frontier node against FP4 rather than BF16.

## 1.0 (2026-12-13)
- First version: 77 nodes, 62 edges, 17 lanes in 6 families, 7 story beats, 62 sources.
