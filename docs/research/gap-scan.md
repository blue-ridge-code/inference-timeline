# Gap scan: published work from this project's research notes

As of 2026-12-29. Every link cited in the lane-crossing and speculation notes that the timeline lacked (439 links) was checked against the fit test: does the work change bytes per token, which memory holds weights or KV, how many tokens are emitted, or the supply of that memory; and is it a dated milestone rather than a repeat of an existing node. Results: 62 new nodes, 195 sources attached to existing nodes, the rest skipped. Lane pairs that the screens found already published are now on the timeline as real nodes, linked to the adjacent-possible ideas they partly realize.

Caveats: many metrics are authors' claims or simulations, labeled by basis on each node. Several arXiv-only nodes are dated by the month in their arXiv ID. A few actors were inferred from author lists and say so in their caveats.

| Id | Lane | Date | Label |
|---|---|---|---|
| fast-dllm | diffusion | 2025-05 | Fast-dLLM (approximate KV cache for diffusion LMs) |
| sparsed | diffusion | 2025-09 | SparseD (sparse attention for diffusion LMs) |
| llada-moe | diffusion | 2025-09-29 | LLaDA-MoE (sparse MoE diffusion LM) |
| dllm-agentic-critique | diffusion | 2026-01 | Critique: diffusion LMs fail as agent backbones |
| dllm-sampling-bottleneck | diffusion | 2026-01 | Critique: diffusion LMs move the bottleneck to sampling |
| roma | hardwired | 2025-03 | ROMA (ROM base model, SRAM LoRA and KV) |
| hnlpu | hardwired | 2025-08 | Hardwired-Neurons LPU (HNLPU) |
| selective-rom-weights | hardwired | 2026-11-24 | Selective ROM weight storage (ROM + LPDDR) |
| spec-cascades | harness | 2024-05 | Speculative cascades |
| rlm-cascade | harness | 2026-06-22 | RLM-Cascade (small model writes, big model verifies) |
| cisco-guard-lpx | harness | 2026-12-01 | Cisco guardrail model on Groq 3 LPX |
| hw-kv-compression | kv | 2025-03 | KV compression engines in hardware (Oaken and others) |
| refrag | kv | 2025-09-01 | REFRAG (chunk-embedding context compression) |
| cross-model-kv-transfer | kv | 2025-10 | Cross-model KV transfer (Cache-to-Cache) |
| nvfp4-kv | kv | 2025-12-08 | NVFP4 KV cache |
| nvidia-tiered-kv | kv | 2026-11-05 | NVIDIA tiered KV: NVFP4 KV, Vera LPDDR5X, CMX flash |
| ssm-copying-critique | linear | 2024-02 | Critique: transformers beat SSMs at copying |
| quamba | linear | 2024-10 | Quantized Mamba (Quamba, Q-Mamba) |
| nemotron-h | linear | 2025-04 | Nemotron-H (hybrid Mamba-Transformer) |
| diffumamba | linear | 2025-11 | DiffuMamba (state-space diffusion LM) |
| mxmoe | lowbit | 2025-05 | Per-expert precision (MxMoE) |
| quant-dllm | lowbit | 2025-10 | Quant-dLLM (2-bit diffusion LMs) |
| bits-on-demand | lowbit | 2026-02 | Per-token bit-width on demand (MoBiQuant, Precision on Demand) |
| normalized-native-4bit | lowbit | 2026-05-07 | Normalized architectures are natively 4-bit |
| rubin-cpx | lpddr | 2025-09 | Nvidia Rubin CPX (GDDR7 prefill GPU) |
| dgx-spark | lpddr | 2025-10 | NVIDIA DGX Spark (FP4 MoE on LPDDR5X) |
| photonic-fabric-memory | memory-supply | 2025-07-18 | Photonic Fabric (HBM over optical links) |
| penguin-photonic-memory | memory-supply | 2026-11 | Penguin photonic memory appliance |
| spec-expert-prefetch | moe | 2025-10 | Draft-guided expert prefetch (SP-MoE, MoE-SpeQ) |
| slicemoe | moe | 2025-12 | SliceMoE (bit-sliced expert caching) |
| analog-foundation-models | photonic | 2025-05 | IBM Analog Foundation Models |
| encharge-en100 | photonic | 2025-05 | EnCharge EN100 (analog in-memory accelerator) |
| ibm-analog-moe | photonic | 2026-03-03 | Analog experts, digital routers (IBM) |
| lumai-iris | photonic | 2026-04-28 | Lumai Iris optical inference server |
| qant-gen2plus-llm | photonic | 2026-11-17 | Q.ANT NPU Gen 2+ runs an LLM with an AMD GPU |
| attacc | pim | 2024-04 | AttAcc (attention on HBM-PIM) |
| mvdram | pim | 2025-03 | MVDRAM (low-bit GEMV in unmodified DDR4) |
| starc | pim | 2025-05 | STARC (sparse KV on HBM-PIM) |
| pimba | pim | 2025-07 | Pimba (state updates in PIM) |
| spec-on-pim | pim | 2025-08 | Speculative decoding on PIM (LP-Spec, AHASD) |
| cxl-pnm-sparse-kv | pim | 2025-10-31 | CXL processing-near-memory selects KV pages (1M tokens) |
| sieve | pim | 2026-05-11 | Sieve (MoE experts split across GPU and HBM-PIM) |
| prh-without-understanding | platonic | 2026-05 | Critique: convergence without understanding |
| prism-photonic-block-select | sparse | 2026-03 | PRISM (photonic KV block selection) |
| xm-sparse | sparse | 2026-11-04 | XM-Sparse (sparse KV in a pooled memory tier) |
| triforce | spec | 2024-04 | TriForce (sparse-KV self-speculation) |
| speculative-edits | spec | 2024-05-14 | Draft-supplied speculation (Cursor, OpenAI Predicted Outputs) |
| qspec | spec | 2024-10 | QSpec / QuantSpec (quantized self-speculation) |
| hetero-drafting | spec | 2025-03 | Draft on CPU or NPU, verify on GPU |
| mamba-drafters | spec | 2025-06 | Mamba drafters for speculative decoding |
| vispec | spec | 2025-09 | ViSpec (vision-aware speculative decoding) |
| dfly2 | spec | 2026-11 | DFly2 (drafter shares target KV and sparse indices) |
| ship-groq | sram | 2026-05-18 | SHIP (Groq SRAM inference pipelines) |
| matmul-free-lm | ternary | 2024-06 | MatMul-free LM (ternary + recurrence) |
| tereffic | ternary | 2025-02 | TerEffic (ternary LLM fully on-chip) |
| tellme | ternary | 2025-04 | TeLLMe (ternary LLM on edge FPGA) |
| mote | ternary | 2025-06 | MoTE (ternary experts, full-precision shared expert) |
| bitrom | ternary | 2025-09-10 | Ternary ROM accelerators (BitROM, TOM) |
| bonsai-ternary | ternary | 2026-04-16 | PrismML Ternary Bonsai (8B) |
| bitacc | ternary | 2026-12-08 | BitAcc (BitNet near-memory decode) |
| lensvlm | vision | 2026-05 | LensVLM (selective expansion of rendered text) |
| vision-decode-tax | vision | 2026-11 | Critique: optical compression's decode tax |

Realizes links added: bitrom → ap-ternary-rom, bitacc → ap-ternary-rom, spec-on-pim → ap-npu-pim, cxl-pnm-sparse-kv → ap-sparse-attn-in-memory, cxl-pnm-sparse-kv → ap-sparse-kv-pool, spec-expert-prefetch → ap-draft-expert-prefetch, starc → ap-sparse-attn-in-memory, tellme → ap-ternary-lpddr, rlm-cascade → ap-small-writes-big-judges, rubin-cpx → ap-split-supply, xm-sparse → ap-sparse-kv-pool
