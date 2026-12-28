# Hyperscaler chips, SRAM challengers and harness classifiers

Checked 2026-12-28. Nodes are in the timeline; this page keeps the reasoning and the gaps.

## What the chips say about the thesis

- **Hyperscalers still stream from HBM, but they now say decode is memory-bound.** Meta
  doubled HBM bandwidth from MTIA 400 to 450 because bandwidth "is the most important
  factor" for GenAI inference. Google's TPU 8i has more HBM bandwidth than the training
  chip 8t and three times Ironwood's SRAM, sized for the KV cache. Maia 200 pins keys and
  values in SRAM. They sit in *Custom HBM accelerators* with the Ascend and Korean chips.
- **SRAM-only is giving way to SRAM plus a second memory.** Groq 3 LPX racks pair 128 GB
  of SRAM with 12 TB of DDR5; Trainium3SR keeps its KV cache in DDR5. d-Matrix argues SRAM
  is too small for frontier weights and bonds compute onto custom DRAM instead (Raptor).
- **On a phone, decode does not speed up with compute.** One community test on Tensor G5
  shows 7.6x prefill but 1.13x decode from the TPU. That is a single forum post.

## Harness: a third route

Routers and cascades (FrugalGPT, RouteLLM) skip big-model calls; compressors (LLMLingua,
LLMLingua-2) shrink the prompt; decision models (Jev, Clef) answer classification steps in
one pass with no decode at all. Jev-as-a-judge shows the cascade pattern: accept confident
verdicts, escalate the rest. These report cost, latency or tokens avoided, not bytes per
token. JEPA models (VL-JEPA) make decoding sparse inside one model; decision models remove
it from the step entirely. That link is our analysis, not a source's.

## Ranking is out of scope

Ranking and recommendation models are bound by many small random embedding lookups, not
by streaming weights and KV cache. MTIA 100-300 serve that work and are not on the map.

## Gaps

- No independent tokens/s or cost measurements for Maia, MTIA, TPU 8i or Trainium3SR.
- TPU 8i GA date and process node; Trainium4 tape-out; Asimov tape-out.
- Whether CS-4 and LPX racks reached customers.
- Raptor's DRAM supplier.
- Jev's size and architecture; TypeSafe's own pages could not be read.
- Not yet checked: Martian, NotDiamond, Llama Guard as a gate, early exit, constrained
  decoding.

## Watch list

| Item | Expected |
| --- | --- |
| TPU 8i general availability | 2027 |
| MTIA 450 mass deployment | Early 2027 |
| Trainium4 | 2H 2027 |
| Maia 300 production | 2027 |
| d-Matrix Raptor launch | 2027 |
| Positron Asimov production | 2H 2027 |
| Cerebras CS-5 | 2027 |
| Jev architecture disclosure or independent cost study | Open |
