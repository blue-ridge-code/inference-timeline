# Speculations from unused lane pairs

*An addendum to "Crossing the inference lanes", as of December 28th 2026.*

Three ideas survive a search of the lane pairs (crossings of two research strands) the main report never used: a small drafting model on a noisy analog or optical chip, with an exact digital model checking its guesses (S1); weights of only −1, 0 and +1 held inside an optical chip (S2b); and a chip etching in only the layers that barely change between model versions (S3).

All three cut the model-weight bytes read from memory per token. The drafter, for instance, saves 32% with an 8B drafter but 5.4% with the 1B drafters now typical (our arithmetic). That matters at batch 1 (one request at a time), as on a phone or a service priced on speed. It fades at batch 64, where many requests share each read and the KV cache dominates: the stored keys and values of past tokens that every new token rereads.

The judge, an Opus-class model, scored 26 pairs. Ten already had published work and it rejected 12 as weak. It added one unscreened pair (S2) and picked five. Full research found S5 published, found S4 pulled no new lever, and split S2: its analog half (S2a) is already a paper. S6 emerged during research and is already shipping. The survivors (S1, S2b, S3) are SPECULATION, the lowest tier: nothing measured, each with a kill test costing GPU-hours or days.

## The outcome

The main report's tiers, highest first: parts shipping, prototype published (code or hardware), paper only, R&D in process, speculation (no public work found). A lever is what an idea cuts during decoding, the token-by-token output phase. SRAM is fast on-chip memory; HBM is high-bandwidth memory stacked beside the chip. Uncited numbers are our arithmetic.

| Idea | Lane pair | Verdict | Lever | Regime | Kill test |
|---|---|---|---|---|---|
| S1 Noisy drafter, exact verifier | Speculative × Photonic & analog | SPECULATION | Bytes per token | Batch 1; edge, latency tier; bytes, energy per token | Simulated noisy 1B drafter |
| S2a Ternary on analog arrays | Ternary × Photonic & analog | PAPER ONLY [8][9] | Bytes per token | Batch 1; edge | None needed |
| S2b Ternary on optical arrays | Ternary × Photonic & analog | SPECULATION | Bytes per token, memory tier | Batch 1; edge, optical server; bytes, energy per token | Phase-error sweep |
| S3 Stability-chosen etched trunk | Representation × Hardwired | SPECULATION (low end) | Memory tier | Batch 1; on-device; off-chip bytes per token | Llama 3 vs 3.1 diff and stitch |
| S4 Context compressor in SRAM | Vision × SRAM-first | REJECTED | None new | Data center | Done on paper |
| S5 Judge-gated answer reuse | Representation × Harness | PROTOTYPE PUBLISHED [24][25][26][27] | Tokens emitted | Data center; any batch; tokens per request | Jev vs tuned cross-encoder |
| S6 KV compression sized to SRAM | KV-cache compression × SRAM-first (from S4) | PARTS SHIPPING [28] | Memory tier | Data center; long context; bytes per token | Does architecture alone suffice? |

## Method

A lane is one strand of the main report's timeline, such as speculative decoding; a pair seeks an idea neither lane holds alone. The 114 unused pairs fell into four groups: 83 never screened (Group 1); 10 lightly searched, with nothing found or discussion only (Group 2); two found only in R&D (Group 3); and 19 with the representation-convergence lane (Group 4).

Following the main report's idea 2 (small model writes, big model judges), a Haiku-class model shortlisted 25 pairs, all from Groups 1 and 4, and drafted each with one prior-art search. The judge added Group 2 pair #26 (speculative × photonic) and scored all 26. Its rule: pull a decode lever by a mechanism that survives batch 64; no published version in the drafts' search; every part exists; a cheap kill test. Its five picks included a second Group 2 pair, ternary × photonic (S2), which never got a draft or one-search screen. The judge then researched each pick, rechecking prior art.

No survivor meets the batch-64 rule; we keep them as batch-1, edge and latency-tier ideas.

## S1. Noisy drafter, exact verifier

**What it is.** In speculative decoding a small "drafter" model guesses several tokens and the full "verifier" model checks them in one pass; the run it keeps is the accepted length. Rejection sampling keeps the output exactly as if the verifier ran alone [35]. S1 puts the drafter on an analog array (memory cells that multiply by summing currents) or its optical (photonic) equivalent, so weights never cross a memory bus. Noise can worsen the guesses but, in our reasoning, cannot make the output wrong, provided the token is sampled digitally from the drafter's read-out scores. No one has measured how analog weight noise changes drafter acceptance; this is the core unknown.

**The arithmetic** (weights only, 8-bit, four guesses per round, 80% kept). Bytes per output token = (4 × drafter bytes + verifier bytes) / expected tokens per round (3.36 here). A 70B verifier with an 8B digital drafter reads (32 + 70)/3.36 = 30.4 GB per token; an analog drafter reads no weights: 70/3.36 = 20.8 GB, 32% less. It stays ahead unless its acceptance rate falls from 80% to about 60%. EAGLE-style heads usually have one layer [5]. With a 1B drafter the best case is 5.4%, and the analog drafter must keep 94.6% of the digital one's accepted length to win at all.

**Closest work.** FOREST stores drafter weights in 3D resistive memory but computes digitally [1]; QSpec drafts with a lower-precision digital copy [2]; IBM's analog foundation models keep 1B-class models usable under simulated noise, but not as drafters [3].

**Case against.** No one has measured how noise changes drafter acceptance, and the nearest hints are poor. On one eFlash cluster (flash cells used as analog weights), Llama-3-8B's math score fell from 0.748 to 0.512 at σ_eff = 0.15, a 31.6% relative loss [4]. An RRAM study of reasoning accuracy, not drafting, found very slight noise occasionally helped and more degraded results sharply [37]. Olifant, a CPU drafter, claims "three orders of magnitude cheaper per token" [6]. A digital rival needs no new physics: a 4-bit 1B drafter (about 0.5 GB) fits noise-free in SRAM on an SRAM-heavy part. An 8B drafter needs 8 billion analog cells, or 16 billion as differential pairs (two cells per weight); no shipping analog part has published LLM-scale capacity. Drafting is sequential, so an array read through analog-to-digital converters must beat a GPU's per-token drafting latency, or energy savings bring no speed.

**Kill test.** In simulation, run IBM's noise-trained Llama-3.2-1B as drafter for a Llama 3.1 verifier. Kill if, at calibrated 1x noise, accepted length falls below that 94.6% bar. Promote only if an analog 8B drafter beats a digital 1B one on bytes per token at equal or better wall-clock time. Cost: a few GPU-hours.

**Who could build it.** IBM Research, FOREST's group or Lumai, which says it runs billion-parameter LLMs optically [7]. We did not search for a ternary optical drafter (S1 with S2b).

## S2b. Ternary weights on optical arrays

**What it is.** Ternary weights take three values: −1, 0 and +1. Microsoft says its BitNet b1.58 ternary models match half-precision (16-bit) ones of the same size and training data [13]. On an optical chip the values map to phase 0, phase π and light off, which we reason are easier to set and hold than 4- or 8-bit levels.

**The arithmetic.** Digital ternary already cuts weight bytes tenfold against 16-bit. A 70B ternary model still reads about 13.8 GB of weights per token at batch 1, assuming ideal 1.58-bit packing (17.5 GB at 2-bit); an optical array reads none. At batch 64 that falls to 0.22 GB per token per request, against roughly 10 GB of KV per request per step for a Llama-3.1-70B-class model at 32K context in 16-bit.

**Closest work.** For optics we found only a ternary laser-based network on small tasks [10] and photonic transformer accelerators with multi-bit weights [11]. We found no Lumai or Q.ANT statement on ternary weights.

**Case against.** Three states relax only the weight: each column still sums many products with 8-bit inputs, so the converters reading answers still need precision; ReTern had to switch on only 16 of 64 rows to fit a 4-bit converter [8]. Digital ternary designs (BitAcc [12]; TOM [42], simulated) claim most of the byte saving without noise. Optics keeps its costs: microrings, tiny ring filters that tune optical weights, drift about 70–100 picometers per degree [14], and light-to-electric conversion per input is untouched. No ternary model we found exceeds a few billion parameters (open BitNet, 2B [38]; Microsoft's paper, 3B [13]; the TriLM/Spectra family [39]).

**Kill test.** The test needs its own noise model of coherent Mach-Zehnder interferometers (the optical elements setting each weight), with shot noise and phase error. Compare BitNet 2B4T with IBM's 4-bit noise-trained Llama-3.2-1B, though 2B against 1B confounds size. Kill if ternary does not tolerate at least the same phase error as 4-bit. Cost: GPU-days.

**Who could build it.** Lumai; Microsoft Research for the model.

## S3. Etched trunk chosen by cross-version stability

**What it is.** Taalas, a startup AMD bought in November [41], etches weights into mask ROM, memory fixed by the chip's photomasks; it says this removes their memory traffic [22], but freezes the model. S3 would measure which blocks (a block is one layer: attention plus feed-forward) barely change between versions of a model family, etch those as a trunk and keep the rest programmable.

**The arithmetic** (Llama 3.1 8B, 4-bit, batch 1). Etching blocks 0–25, a cut at about 80% depth borrowed from OLMo2's representation profile [16], covers about 76% of per-token weight bytes. The programmable rest, about 0.92 GB per token, is a fourfold cut against all-HBM and too big for on-die SRAM. Etching everything and carrying a 1-bit correction for every layer reads about the same bytes (~0.94 GB) as BitDelta does for fine-tunes [19]; it needs no guess about which layers stay still, though no one has shown 1-bit deltas suffice across a pretraining update.

**Closest work.** From base to instruct (a pretrained model against its chat-tuned version), per-model mean change per block runs from 0.6% to 16% [15], though Gemma-1-2B's reached 61%. In OLMo2-32B, base against its fine-tuned (SFT) version, CKA (a similarity score of layer outputs) stays above 0.98 through layers 0–56 [16]; the 80% cut is ours. ROM-plus-adapter chips (frozen model, small trainable add-on) already serve that case. US 11,586,890 keeps fixed weights in ROM and fine-tuned ones in writable memory, choosing per weight [40]. A Qwen3-8B design stores "selected" weights in ROM; its abstract gives no rule, and we did not read the full text [20]. "Burn the Backbone", a simulation not peer reviewed, chose by fine-tuning tests [21]. Nobody we found chooses by cross-version stability.

**Case against.** Llama 3.1 was continued pretraining (more training of an existing model, here on long-context and multilingual data) [18]; we found no published per-layer diff. Qwen3 changed its attention and describes no weight inheritance [17]; we infer it was trained from scratch. Which layers stay still depends on the update: supervised fine-tuning moves the top layers [15][16], continued pretraining the shallow ones [23]. A chip picks one set at tape-out, when the design goes to the factory. "Burn the Backbone" found adapters spread across all expert layers beat unfreezing whole layers [21]. Taalas says a new model changes two of about 100 metal layers, a two-month turn [22], so re-etching unshipped stock is cheap; fielded chips already use adapters in SRAM.

**Strongest form.** Etch everything; carry 1-bit deltas only for blocks whose drift exceeds a threshold.

**Kill test.** On one 80 GB GPU in about a day, compare each Llama 3-to-3.1 block change with 4-bit rounding error. Then stitch the older model's blocks 0 to k onto the newer model's rest, sweep k, and score perplexity and the benchmarks 3.1 improved most (RULER, a long-context test; MGSM, multilingual math). Kill if no k of at least half the blocks keeps most of the newer model's gain, or if a 1-bit delta on all layers matches the best split.

**Who could build it.** AMD with Taalas; the Shanghai Jiao Tong and Microsoft Research ROM-plus-SRAM team.

## By-products for the timeline

- **S5, prototype published.** A semantic cache answers a similar query from storage, emitting no tokens. An open-source pull request adds TypeSafe's Jev, a calibrated judge (one whose confidence matches its accuracy), to check hits [24]. vCache [25], Apple's Krites [26] and a December study [27] cover verified caching; the study found a loose threshold "serves a wrong answer on 11-34% of requests".
- **S6, parts shipping.** Cerebras says each of Kimi K3's 24 dense-layer wafers (of 59) holds one dense layer plus its KV in the remaining SRAM, using hybrid attention and an 8-bit cache [28]. SambaNova's SnapStream claims fourfold better on-chip memory use, but budgets its batch gain to HBM [29]. Groq's SHIP calls KV capacity a key decode bottleneck and wants more SRAM [30].
- **S2a, paper only.** ReTern [8] and PIM-LLM [9], both simulations.
- **S4, rejected for pulling no new lever.** Context compression is published [31]; an SRAM-held encoder saves under 0.5% of weight bytes per decode step, under 0.001% per request (assuming a 500-token output). An NVIDIA vendor blog puts encoders on cheaper GPUs [32].

## What the cascade showed

One-search checks caught photonic block selection [33] and confidence-driven bit escalation [34], but cannot prove absence. The Haiku-class model skipped Groups 2 and 3, already screened; the judge added both Group 2 pairs by hand, and they yielded two of three survivors. A model ranking by surface interest skips pairs marked "none found", where gaps live.

## Timeline changes

The timeline gains three SPECULATION entries in its convergence track (ideas built from lane pairs) and three dated by-products in existing lanes.

| Id | Lane or lane pair | Date | Tier | Source |
|---|---|---|---|---|
| S1 | Convergence (Speculative × Photonic & analog) | 2026-12-28 | SPECULATION | This report |
| S2b | Convergence (Ternary × Photonic & analog) | 2026-12-28 | SPECULATION | This report |
| S3 | Convergence (Representation × Hardwired) | 2026-12-28 | SPECULATION | This report |
| S5 | Harness | 2026-12-01 (study; PR undated) | Prototype published | [24][25][26][27] |
| S6 | SRAM-first chips, link from KV-cache compression | 2026-10-22 | Parts shipping (vendor claim) | [28] |
| S2a | Ternary × Photonic & analog | 2025-03-31 | Paper only | [8][9] |

## Limits

S1 and S2b shared about 20 searches and fetches: arXiv, ACL, ICLR and NeurIPS proceedings, vendor press, one Chinese-language and two patent-style queries, plus photonic-accelerator papers and Lumai and Q.ANT material. S3 covered arXiv, ACM hits, USPTO and Justia patents, Chinese-language and Taalas-AMD coverage.

We did not query Google Patents, Semantic Scholar, CNKI (China's main academic database), ISSCC or Hot Chips directly; general web search carried patent and Chinese queries. Blocked fetches cost us The Register's Lumai article, The Next Platform's Trainium3SR article, the DeepSeek-V3 config and the Google Patents page for US 11,586,890. The S5 pull request fetch was rate-limited; its details come from a search snippet. We took many late-2026 arXiv IDs from search results unchecked.

## Appendix: Sources

1. FOREST, RRAM drafter for speculative decoding. https://arxiv.org/pdf/2611.27701 (arXiv, Nov 2026)
2. QSpec. https://arxiv.org/html/2410.11305v2 (arXiv, Oct 2024)
3. IBM, Analog Foundation Models. https://arxiv.org/html/2505.09663v3 (NeurIPS 2025)
4. eFlash analog in-memory cluster running LLaDA-8B and Llama-3-8B. https://arxiv.org/html/2611.32223 (arXiv, Nov 2026; DATE 2027)
5. One-layer EAGLE-style drafters. https://arxiv.org/pdf/2602.21224 (arXiv, Feb 2026)
6. Olifant, memory-based drafter. https://arxiv.org/html/2611.16714v1 (arXiv, Nov 2026)
7. Lumai launches Iris optical LLM system [vendor]. https://lumai.ai/resources/lumai-launches-the-worlds-first-optical-computing-system-for-real-time-billion-parameter-llm-inference (Apr 28th 2026)
8. ReTern. https://arxiv.org/abs/2506.01140 (arXiv, Jun 2025)
9. PIM-LLM. https://arxiv.org/abs/2504.01994 (arXiv, Mar 31st 2025)
10. Skalli et al., optical neural network with ternary weights. https://arxiv.org/abs/2409.01042v1 (arXiv, Sep 2024)
11. Lightening-Transformer. https://arxiv.org/pdf/2305.19533 (HPCA 2024)
12. BitAcc (design paper). https://arxiv.org/html/2612.09494 (arXiv, Dec 6th 2026)
13. BitNet b1.58, JMLR vol. 26. https://www.jmlr.org/papers/volume26/24-2050/24-2050.pdf (2025)
14. SKYLIGHT photonic tensor core. https://arxiv.org/html/2602.19031 (arXiv, Mar 2026)
15. Wang, Block-Level Weight-Space Structure Persists Under Post-Training. https://arxiv.org/pdf/2609.26147 (arXiv, Sep 2026)
16. A Layer-wise Analysis of Supervised Fine-Tuning. https://arxiv.org/pdf/2604.11838 (arXiv, Apr 2026)
17. Qwen3 Technical Report. https://arxiv.org/pdf/2505.09388 (arXiv, May 2025)
18. Llama 3.1 continued pretraining, as described in arXiv 2511.08579. https://arxiv.org/pdf/2511.08579 (arXiv, Nov 2025)
19. BitDelta. https://arxiv.org/abs/2402.10193 (NeurIPS 2024)
20. Selective ROM Weight Storage for Responsive LLM Control on Edge Robots. https://arxiv.org/abs/2611.28563 (arXiv, Nov 24th 2026)
21. Mei, Burn the Backbone, Program the Expert. https://www.researchsquare.com/article/rs-12194881/v1 (Research Square, Dec 21st 2026; simulation, not peer reviewed)
22. The Register on Taalas HC1 [vendor claims]. https://www.theregister.com/a/5284344 (2026)
23. Freeze Deep, Train Shallow. https://arxiv.org/pdf/2605.11416 (arXiv, May 2026)
24. vector-cache PR #6, TypeSafe Jev judge for semantic cache hits. https://github.com/shivendrasoni/vector-cache/pull/6 (date not read; fetch rate-limited; details from search snippet)
25. vCache. https://arxiv.org/pdf/2502.03771 (ICLR 2026)
26. Krites. https://arxiv.org/pdf/2602.13165 (arXiv, Feb 2026)
27. Synchronous Verified Semantic Caching: An Empirical Study. https://arxiv.org/abs/2611.40702 (arXiv, Dec 1st 2026)
28. Cerebras, How we deploy trillion-parameter frontier models [vendor]. https://www.cerebras.ai/blog/how-we-deploy-trillion-parameter-frontier-models-on-cerebras (Oct 22nd 2026)
29. SnapStream. https://arxiv.org/html/2511.03092 (arXiv, v6 Apr 2026)
30. SHIP: SRAM-Based Huge Inference Pipelines. https://proceedings.mlsys.org/paper_files/paper/2026/file/9c20f16b05f5e5e70fa07e2a4364b80e-Paper-Conference.pdf (MLSys 2026)
31. REFRAG. https://arxiv.org/pdf/2509.01092 (NeurIPS 2025)
32. NVIDIA, When to use encode-prefill-decode disaggregation [vendor]. https://developer.nvidia.com/blog/when-to-use-encode-prefill-decode-disaggregation-to-accelerate-multimodal-model-serving/ (Sep 2026)
33. PRISM, photonic block selection. https://arxiv.org/abs/2603.21576 (arXiv, Mar 2026)
34. Precision on Demand. https://arxiv.org/pdf/2611.14418 (arXiv, Nov 2026)
35. Lossless but Not Free. https://arxiv.org/abs/2607.17283 (arXiv, Jul 2026)
36. SemiAnalysis on AWS Trainium3SR [secondary]. https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna (Dec 4th 2026)
37. RRAM reasoning-under-noise study. https://arxiv.org/html/2603.13725v1 (arXiv, Mar 2026)
38. BitPrefill, naming BitNet-b1.58-2B4T as the largest open model in the family. https://arxiv.org/pdf/2611.26657 (arXiv, Nov 2026)
39. Spectra 1.1, TriLM ternary family. https://arxiv.org/html/2506.23025v1 (arXiv, Jun 2025)
40. US 11,586,890, Sparse finetuning for artificial neural networks (assignee and claims not verified). https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11586890
41. AMD acquires Taalas [vendor]. https://newsroom.amd.com/news/amd-acquires-taalas-ai-inference/ (closed Nov 17th 2026)
42. TOM, ternary ROM-plus-SRAM accelerator (simulated). https://arxiv.org/html/2602.20662 (arXiv, Feb 2026)
