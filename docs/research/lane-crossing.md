# Lane-crossing study (2026-12-28)

The 19 technique lanes were crossed with each other (171 unordered pairs, no self-crosses), scored 1-5 for interest, screened (88 pairs scoring 3+), re-ranked on evidence and likely effect on energy per token, and the top eight researched in depth. Two rounds of independent editor review followed.

- Report: [Crossing the inference lanes](https://claude.ai/artifact/VdaSqF1J6YfpA8YWwuNt73) (private doc; Report and Appendices tabs).
- All 171 pairs with scores: [lane-crossing-pairs.csv](lane-crossing-pairs.csv).
- Timeline: eight adjacent-possible nodes in the Convergences lane (`ap-sparse-kv-pool`, `ap-small-writes-big-judges`, `ap-draft-expert-prefetch`, `ap-diffusion-analog`, `ap-sparse-attn-in-memory`, `ap-ternary-rom`, `ap-hardwired-recurrent`, `ap-hardwired-drafter`), plus HiSparse as the shipping, partial realization of the first.

Ranking (by evidence tier; ties by commercial pull): 1 sparse KV in a pooled tier (parts shipping); 2 small model writes, big model judges; 3 draft-guided expert prefetch; 4 diffusion models on analog chips (all prototype published); 5 sparse attention inside memory; 6 ternary weights in ROM or memory (paper only); 7 hardwired recurrent hybrid (R&D in process); 8 hardwired drafter (speculation). None has a measured energy-per-token figure.

The report proposes one candidate prediction per idea. None is in the ledger: predictions need the owner's approval (AGENTS.md gate).

Limits: one AI agent set the interest scores before any evidence, unvalidated; searches were light (abstracts, blogs, vendor pages); patents and Chinese-language sources were not searched.
