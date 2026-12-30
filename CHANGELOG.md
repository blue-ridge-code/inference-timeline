# Changelog

## Unreleased

### Gap scan
- Added 62 nodes for published work cited in the project's research notes but missing from the timeline, including lane pairs already realized in print (see `docs/research/gap-scan.md`). Attached 195 further sources to existing nodes. Linked published work to the adjacent-possible ideas it partly realizes. No predictions added.

### Speculation scouting
- Added three SPECULATION-tier adjacent-possible nodes from unused lane pairs (see `docs/research/speculations.md`): noisy analog drafter with an exact digital verifier, ternary weights on photonic arrays, and etching only the layers versions share. Added three by-products as ordinary nodes: decision-model-gated answer reuse (harness), Cerebras sizing KV to on-wafer SRAM (vendor claim), and ternary LLMs on analog in-memory arrays (simulation). 13 sources added. No predictions added.

### Lane-crossing study
- Added eight adjacent-possible nodes from crossing the technique lanes (see `docs/research/lane-crossing.md`), each with its combining inputs, and HiSparse (sparse KV offload, in SGLang) as a partial realization of the first. 14 sources added. No predictions added.

### Site
- The timeline's horizontal scrollbar now stays pinned to the bottom of the screen.

### Chips and harness (D-020)
- Added custom HBM accelerators: Google TPU Ironwood and TPU 8i, AWS Trainium3 and Trainium4, Microsoft Maia 200 and Maia 300, Meta MTIA 450 and 500. Added Google Tensor G5 to the LPDDR lane with a community benchmark showing decode barely gains from the TPU.
- SRAM-first: split the combined Groq/Cerebras node into GroqChip 1 and Cerebras WSE-3 (old id kept as an umbrella), added Cerebras CS-4 and Groq 3 LPX production; corrected Groq 3, the Nvidia-Groq deal, Trainium3SR (512 GB SRAM is per rack; KV in DDR5) and Positron (memory per chip), with corrections logged.
- Added d-Matrix Raptor (compute bonded on custom DRAM) to *Compute in or on memory*, and Corsair's production status.
- New lane *Harness: route, compress, decide*: FrugalGPT, LLMLingua, LLMLingua-2, RouteLLM, Jev, Jev-as-a-judge cascade, and open decision models (Clef, Strands Decider).

### Lanes (D-019)
- Lanes now describe technical approaches. Retired *Domestic Chinese stack* and *Korean NPUs and software*; their chips (Ascend 910B/950PR/950DT, DeepInfer, REBEL-Quad, RNGD, FuriosaAI Gen 3) moved to the new *Custom HBM accelerators* lane with region tags. *Processing in memory* is renamed *Compute in or on memory*.

### Issue #11 results
- Added Motif 3 (GDLA latent KV), SOCAMM2 for Vera Rubin, and HBM4E samples.
- Updated DX-M2 (MPW prototype; volume target Q4 2027; slip noted), Samsung LPDDR5X-PIM (vendor-measured ~3x; sampling unconfirmed), HBF (samples slipped to 2027; OCP spec; correction logged), FuriosaAI Gen 3 (HBM4/4E; sampling 1H 2028).

### Korea tracker
- Nodes may carry `regions` (ISO country codes), with names in `vocab.region`. The timeline has a **Region** filter (`?region=KR` in the URL), the detail panel shows the region, and the Add form takes regions.
- Added 18 Korea-tagged nodes, 3 lanes (*Processing in memory*, *Korean NPUs and software*, *Memory supply (HBM, HBF)*), 16 edges and 32 sources: SKT A.X K1/K2, LG K-EXAONE 1 and 2, Upstage Solar Open 1 and 2, Rebellions REBEL-Quad, FuriosaAI RNGD and its third generation, Samsung and SK hynix PIM, DeepX DX-M2, Samsung and SK hynix HBM4, HBF, the sovereign model program, and one adjacent-possible node (edge NPU on PIM memory), partly realized by DX-M2. No predictions added. An editor review dropped the contest-score, data-centre and acquisition nodes as off-scope for an inference map.
- Watch list and pushback on the thesis: `docs/research/korea-tracker.md`.

### Predictions
- Withdrew `p-hardwired-hybrid` and replaced it with `p-hardwired-kv-light`, which has explicit measures, a resolution rule, and a check-by date of 2027-12-31 chosen from the HC2 and AMD timeline. The 128K on-chip context criterion was physically out of reach and has been replaced by a relative target of 4x HC1's context, served without HBM.

### Schema and site
- Predictions may carry `rationale` and `resolution_rule`, and criteria may carry `measure`. The site shows them on the prediction cards.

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
