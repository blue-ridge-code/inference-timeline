# Korea tracker

What Korea is doing on inference: models, chips, memory. The nodes live in the main
timeline, tagged `regions: ["KR"]`; open the site with `?region=KR` to see them lit.
Last checked 2026-12-28.

## Read against the thesis

The map's thesis is that decode is memory-bound, so lineages either move fewer bytes or
move memory off HBM. Korea sits on both sides of that bet.

- **Its moat is HBM.** SK hynix reportedly holds about two-thirds of Nvidia's HBM4
  orders for Vera Rubin, and Samsung most of the rest. Every lineage on this map that
  routes around HBM (SRAM-first, LPDDR, hardwired) is a lineage that routes around
  Korea's largest export. SemiAnalysis's headline ("Nvidia wins, Hynix loses") is about
  the sovereign spending flowing to Nvidia GPUs, not to Korean chips.
- **Its own NPUs still use HBM.** REBEL-Quad (144 GB HBM3E) and RNGD (HBM3) compete
  with GPUs on cost and power, not on the memory bottleneck. They sit in the
  *Korean sovereign stack* lane, not in the LPDDR lane.
- **Its answer to "move fewer bytes" is processing in memory.** Samsung's LPDDR5X-PIM
  and SK hynix's AiM do the decode-time matrix-vector work inside the DRAM. DeepX's
  DX-M2 on LPDDR5X-PIM is the clearest all-Korean path to inference without HBM, so it
  is on the board as an adjacent-possible node. The 6.7x figure is a simulation.
- **Its models move fewer bytes, mostly with methods from other labs.** A.X K2's Sparse Gated
  Attention resembles DeepSeek's DSA indexer on MLA; Solar Open 2 is a 3:1 linear-to-full
  hybrid like Kimi and Qwen3-Next; K-EXAONE uses a 3:1 sliding-window hybrid. SKT's per-head
  gating is its own addition; the rest are fast, competent adoptions.

## Watch list

| Item | Expected | What would change the map |
| --- | --- | --- |
| Dokpamo phase 3: final two teams | Early 2027 | Which model lineages keep state GPU support |
| DeepX DX-M2 first silicon | By Mar 2027; volume fall 2027 | Measured tokens/s and watts on a 20B+ model |
| DX-M2 or any NPU shipping with LPDDR5X-PIM | 2027-28 | Realizes `ap-npu-pim` |
| HBF samples and first HBF inference device | Samples 2H 2026 (unconfirmed); device early 2027 | A non-DRAM memory tier for weights |
| FuriosaAI third generation (2nm, with Broadcom) | Not announced | Whether a Korean NPU moves to HBM4 or off HBM |
| Rebellions and Furiosa listings | Furiosa IPO talk for 2027 | Scale and disclosure |
| Samsung Mach-1 (LPDDR inference chip, announced 2024) | No shipment found | Add a node only with evidence it shipped |
| SKT A.X / LG EXAONE / Upstage Solar next releases | 2027 | Any original attention or KV method |

## Not yet covered

Naver HyperCLOVA X, NC AI VAETKI, Motif 3 architecture, KT, Kakao. Add them as nodes
with `regions: ["KR"]` when someone checks the sources.
