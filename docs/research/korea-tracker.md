# Korea tracker

What Korea is doing on inference: models, chips, memory. The nodes live in the main
timeline, tagged `regions: ["KR"]`; open the site with `?region=KR` to see them lit.
Last checked 2026-12-28.

## Read against the thesis

The map's thesis is that decode is memory-bound, so lineages either move fewer bytes or
move memory off HBM. Korea sits on both sides of that bet.

- **Its moat is DRAM, and HBM most of all.** SK hynix reportedly holds about two-thirds
  of Nvidia's HBM4 orders for Vera Rubin, and Samsung is the other named supplier.
  Routing around HBM moves the money to other DRAM (LPDDR, GDDR), much of it still
  Korean. Only the SRAM-first and hardwired lanes route around Korean memory entirely.
- **Sovereign spending goes mostly to Nvidia.** The government's data-centre plan (about
  $919B for 8.4 GW by 2029, per SemiAnalysis) buys GPUs; it changes no lineage, so it is
  not a node. What the "Hynix loses" in the article's headline means is behind the
  paywall and is not confirmed here.
- **Its own NPUs still use HBM.** REBEL-Quad (144 GB HBM3E, CoWoS-S packaging) and RNGD
  (48 GB HBM3) compete with GPUs on cost and power, not on the memory bottleneck. They sit
  in the *Custom HBM accelerators* lane with the Ascend and hyperscaler chips, not in the LPDDR lane.
- **Its answer to "move fewer bytes" is processing in memory.** Samsung's LPDDR5X-PIM and
  SK hynix's AiM do the decode-time matrix-vector work inside the DRAM. DeepX's DX-M2 is
  taped out with LPDDR5X-PIM, which partly realizes the adjacent-possible node "edge NPU on
  PIM memory". DeepX's own simulation shows 6.7x tokens/s at 2.7x the power; nothing has
  been measured on silicon.
- **Its models move fewer bytes, mostly with methods from other labs.** A.X K2's Sparse
  Gated Attention resembles DeepSeek's DSA indexer on MLA; Solar Open 2 is a 3:1
  linear-to-full hybrid like Kimi and Qwen3-Next; K-EXAONE uses a 3:1 sliding-window hybrid.
  SKT's per-head gating is its own addition; the rest are adoptions of published methods.

## Watch list

| Item | Expected | What would change the map |
| --- | --- | --- |
| DeepX DX-M2 first silicon | Mar 2027; samples Q2 2027; initial shipments Q4 2027; full production 2028 | Measured tokens/s and watts on a 20B+ model with PIM on and off |
| Other NPUs shipping with LPDDR5X-PIM | 2027-28 | Fully realizes `ap-npu-pim` |
| Samsung LPDDR5X-PIM leaves validation | 2027 | Moves the node from expected to product |
| HBF samples and first HBF inference device | Sandisk target 2H 2026 for samples, shipment not checked; device early 2027 | A non-DRAM memory tier for weights |
| FuriosaAI third generation (2nm, with Broadcom) | Not announced | Whether a Korean NPU moves to HBM4 or off HBM |
| Samsung Mach-1 (LPDDR inference chip, announced 2024) | No shipment found | Add a node only with evidence it shipped |
| SKT A.X / LG EXAONE / Upstage Solar next releases | 2027 | Any original attention or KV method |

Note only, not tracked as nodes: the sovereign program's final two teams are due in early
2027 (phase 2 scores: SKT 70.6, Upstage 69.9, LG 69.0; Motif cut at 65.8).

## Not yet covered

Naver HyperCLOVA X, NC AI VAETKI, Motif 3 architecture, KT, Kakao, Rebellions/Furiosa HBM3E refreshes (Renegade+), SK hynix SOCAMM (LPDDR modules) for Nvidia. Add them as nodes
with `regions: ["KR"]` when someone checks the sources.
