import json, copy, sys
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src, encoding="utf-8"))
N = {n['id']: n for n in d['nodes']}
TODAY = "2026-12-15"
S = {s['id']: s for s in d['sources']}
def src_add(id, title, url, publisher, date=None):
    if id not in S:
        s = dict(id=id, title=title, url=url, publisher=publisher, date=date); d['sources'].append(s); S[id] = s
def correct(nid, field, new, source, note=None):
    n = N[nid]; old = n.get(field)
    n.setdefault('corrections', []).append({k: v for k, v in dict(on=TODAY, field=field, was=old, now=new, source=source, note=note).items() if v is not None})
    n[field] = new
def verify(nid, *sources):
    n = N[nid]; n['verified_on'] = TODAY
    for s in sources:
        if s not in n['sources']: n['sources'].append(s)

d['schema_version'] = "1.1"
m = d['meta']; m['as_of'] = TODAY
m['notes'] += [
  "All edges point from influence to descendant; the edge type is read from the descendant's side (a critique 'critiques' its source).",
  "The thesis holds for decode at small batch. Prefill and large-batch serving are compute-bound; lineages are not all aimed at the same bottleneck.",
  "Corrections to dated history are logged per node in 'corrections' rather than silently overwritten.",
  "Predictions are frozen once committed: claim, criteria, made_on and check_by never change. Revise by adding a new prediction with 'supersedes' and withdrawing the old one."
]
m['extension_rules'] += [
  "Add a prediction by appending to 'predictions' with status 'open'. Resolve it by setting status, resolved_on, per-criterion 'met' and evidence; never edit its claim or criteria.",
  "When reality arrives for a frontier node, add the real node, a 'realizes' edge to the placeholder, and resolve the linked predictions."
]
m['renderer_hints']['predictions'] = "Show open predictions on frontier nodes; scorecard counts by status over resolved_on."
d['time']['now'] = TODAY

# --- sources
src_add("nvidia-nvfp4", "Introducing NVFP4 for efficient and accurate low-precision inference", "https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference", "NVIDIA", "2025-06")
src_add("amd-mxfp4", "NVFP4 to MXFP4 requantization on MI350X/MI355X", "https://rocm.blogs.amd.com/software-tools-optimization/nvfp4-to-mxfp4/README.html", "AMD ROCm blog")
src_add("cset-910b", "Pushing the Limits: Huawei's AI Chip Tests U.S. Export Controls", "https://cset.georgetown.edu/publication/pushing-the-limits-huaweis-ai-chip-tests-u-s-export-controls/", "CSET")
src_add("reuters-910b", "Factbox: How Huawei plans to rival Nvidia (Baidu 910B order)", "https://techcentral.co.za/huawei-plans-take-on-nvidia-in-ai-chips/234753/", "Reuters via TechCentral", "2023-11-07")
src_add("hf-bitcpm", "openbmb/BitCPM-CANN-3B model card", "https://huggingface.co/openbmb/BitCPM-CANN-3B", "Hugging Face")
src_add("aboutamazon-trn3sr", "Amazon unveils Trainium3SR (re:Invent 2026)", "https://vmblog.com/news/amazon-unveils-trainium3sr-a-faster-ai-inference-chip-plus-new-trainium-graviton-and-nitro-advancements/", "VMblog", "2026-12-01")
src_add("amd-taalas-pr", "AMD Acquires Taalas to Advance Compute Solutions for AI Inference", "https://ir.amd.com/news-events/press-releases/detail/1296", "AMD", "2026-08-06")
src_add("tpu-amd-taalas-close", "AMD Completes Acquisition of Taalas", "https://www.techpowerup.com/354943/amd-completes-acquisition-of-taalas-to-advance-ai-inference-innovation", "TechPowerUp", "2026-11-17")
src_add("siliconangle-taalas-hc1", "Taalas raises $169M to develop model-specific AI chips", "https://siliconangle.com/2026/02/19/taalas-raises-169m-funding-develop-model-specific-ai-chips/", "SiliconANGLE", "2026-02-19")
src_add("newstack-deepinfer", "DeepSeek open-sources the inference engine behind its API", "https://thenewstack.io/deepseek-deepinfer-huawei-nvidia/", "The New Stack", "2026-10-20")
src_add("technode-deepinfer", "DeepSeek opens production inference code for Huawei Ascend chips", "https://technode.com/2026/12/02/deepseek-opens-production-inference-code-for-huawei-ascend-chips/", "TechNode", "2026-12-02")
src_add("arxiv-2612.11484", "MiniMax-M4: Scaling Model Intelligence Under Compute Constraints", "https://arxiv.org/abs/2612.11484", "arXiv")
src_add("mistral-large-4", "Mistral Large 4 public preview (release note)", "https://docs.mistral.ai/resources/release-note/2026-10-06-mistral-large-4-public-preview", "Mistral", "2026-10-06")
src_add("tpu-crescent-2025", "Intel Unveils Crescent Island Data Center GPU", "https://www.techpowerup.com/341894/intel-unveils-crescent-island-data-center-gpu-with-xe3p-architecture-and-160-gb-of-memory", "TechPowerUp", "2025-10-14")
src_add("qualcomm-ai200-pr", "Qualcomm Unveils AI200 and AI250", "https://www.qualcomm.com/news/releases/2025/10/qualcomm-unveils-ai200-and-ai250-redefining-rack-scale-data-cent", "Qualcomm", "2025-10-27")
src_add("bloomberg-950dt", "DeepSeek plans 160,000 Huawei Ascend 950DT chips (Bloomberg via The Edge)", "https://theedgemalaysia.com/node/816910", "The Edge Malaysia", "2026-09-04")
src_add("ltd-prelude", "OpenEuroLLM Releases Fully Open Prelude 9B Base Model", "https://letsdatascience.com/news/openeurollm-releases-fully-open-prelude-9b-base-model-85366133", "Let's Data Science", "2026-12-03")
src_add("marktech-kolibri", "Aleph Alpha releases Kolibri, a 78.1B open-weight English-German MoE", "https://www.marktechpost.com/2026/10/04/aleph-alpha-releases-kolibri-a-78-1b-open-weight-english-german-moe-model-with-only-3-46b-active-parameters/", "MarkTechPost", "2026-10-04")
src_add("raschka-olala", "Olala v1.0 Mini 7A1B architecture", "https://sebastianraschka.com/llm-architecture-gallery/models/olala-v1-0-mini-7a1b/", "Sebastian Raschka")
src_add("arxiv-2607.05147", "DSpark: Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation", "https://arxiv.org/abs/2607.05147", "arXiv")
src_add("vllm-dspark", "How we trained the fastest DSpark for Kimi-K3", "https://vllm.ai/blog/2026-09-15-kimi-k3-dspark", "vLLM", "2026-09-15")
src_add("converge-groq", "Nvidia–Groq licensing deal (context in Taalas launch coverage)", "https://convergedigest.com/108820-2/", "Converge Digest")
src_add("mwl-trn3sr-cerebras", "AWS launches chip combination for faster AI replies", "https://www.mobileworldlive.com/ai-cloud/aws-launches-chip-combination-for-faster-ai-replies/", "Mobile World Live", "2026-12-02")

# --- gaps
n = N['fp4-hw']; n.pop('needs_source', None); verify('fp4-hw', 'nvidia-nvfp4', 'amd-mxfp4')
n['summary'] = "4-bit float formats (OCP MXFP4, NVIDIA NVFP4) run natively on Blackwell tensor cores; AMD MI350/355 run MXFP4."
n = N['ascend-910b']; n.pop('needs_source', None); verify('ascend-910b', 'cset-910b', 'reuters-910b')
n['caveat'] = "Huawei never formally announced the 910B; the date is when orders and drivers surfaced (Baidu order, Aug 2023)."
correct('bitcpm', 'date', '2026-05', 'hf-bitcpm', 'Released around mid-to-late May 2026')
correct('bitcpm', 'date_precision', 'month', 'hf-bitcpm'); N['bitcpm'].pop('board_date', None); verify('bitcpm', 'hf-bitcpm')
N['bitcpm']['summary'] = "Ternary LLMs (0.5B–8B) trained end to end on Ascend 910B."
correct('trainium3sr', 'date', '2026-12-01', 'aboutamazon-trn3sr', 'Announced at re:Invent 2026, limited preview')
correct('trainium3sr', 'date_precision', 'day', 'aboutamazon-trn3sr'); correct('trainium3sr', 'date_status', 'confirmed', 'aboutamazon-trn3sr')
N['trainium3sr'].pop('board_date', None); verify('trainium3sr', 'aboutamazon-trn3sr', 'mwl-trn3sr-cerebras')
N['trainium3sr']['summary'] = "Pairs Trainium3 (HBM, prefill) with a new SRAM decode chip; 512 GB SRAM and 41 PB/s aggregate claimed."
N['trainium3sr']['metrics'] = [{"name":"Ergo output speed","value":2200,"unit":"tokens/s","basis":"vendor claim"}]
N['trainium3sr']['supply_chain'] = {"avoids_hbm": True, "memory": "SRAM (decode chip); Trainium3 prefill still uses HBM"}

# --- post-mid-2026 rechecks
verify('msa2', 'arxiv-2612.11484'); N['msa2']['summary'] = "Sparse attention co-designed with GPU limits, in every layer of the 2.74T-parameter MiniMax-M4."
correct('openeurollm', 'date', '2026-12-03', 'ltd-prelude'); verify('openeurollm', 'ltd-prelude')
correct('kolibri', 'actors', ['Aleph Alpha'], 'marktech-kolibri', 'Was listed as a country'); verify('kolibri', 'marktech-kolibri')
N['kolibri']['summary'] = "78B total, 3.46B active: 6 of 384 experts plus 1 shared; 4:1 sliding-window/global attention."
N['kolibri']['metrics'][0]['value'] = 3.46
correct('mistral-large-4', 'date', '2026-10-06', 'mistral-large-4', 'Public preview Oct 6; weights ~Oct 29'); verify('mistral-large-4', 'mistral-large-4')
N['mistral-large-4']['caveat'] = "Attention details (MLA, DSA, 3:1 layers) come from the LLM gallery, not checked against a Mistral paper."
correct('olala', 'actors', ['OVHcloud (OVHai LLM)'], 'raschka-olala', 'Was listed as a country')
correct('olala', 'summary', "29 Mamba-3 layers plus 7 differential attention layers, each with LatentMoE; 6.8B total, ~1B active.", 'raschka-olala', 'Attention type was given as gated attention')
verify('olala', 'raschka-olala')
verify('dspark', 'arxiv-2607.05147', 'vllm-dspark')
N['dspark']['summary'] = "Semi-autoregressive parallel drafter extending DFlash; in DeepSeek-V4 production serving."
N['dspark']['metrics'] = [{"name":"per-user speed vs MTP-1 baseline","value":"+60–85%","unit":None,"basis":"vendor claim"}]
correct('deepinfer', 'date', '2026-10-20', 'newstack-deepinfer', 'Open-sourced Oct 20 for Blackwell and Ascend 950; Ascend production code followed Dec 2')
verify('deepinfer', 'newstack-deepinfer', 'technode-deepinfer')
N['deepinfer']['summary'] = "DeepSeek's production inference engine (V4.1 Flash, DSpark), open-sourced for Blackwell and Ascend 950."
verify('amd-taalas', 'amd-taalas-pr')
N['amd-taalas']['summary'] = "Definitive agreement announced; a new model changes 2 of ~100 metal layers."
verify('ascend-950dt', 'bloomberg-950dt'); N['ascend-950dt']['caveat'] = "Reported plan, not delivered; 950DT was slated to ship Q4 2026 and delivery may take over a year."
verify('intel-crescent', 'tpu-crescent-2025'); N['intel-crescent']['caveat'] = "Sampling in 2H 2026; broad availability expected 2027. First announced Oct 2025 with 160 GB."
correct('qualcomm', 'date', '2025-10-27', 'qualcomm-ai200-pr', 'Was dated by a July 2026 analyst note; the products were announced Oct 2025')
correct('qualcomm', 'label', 'Qualcomm AI200', 'qualcomm-ai200-pr')
correct('qualcomm', 'summary', "Inference card with 768 GB LPDDR; available 2026.", 'qualcomm-ai200-pr', 'Near-memory compute belongs to AI250 (2027)')
correct('qualcomm', 'date_precision', 'day', 'qualcomm-ai200-pr'); verify('qualcomm', 'qualcomm-ai200-pr')
correct('taalas-hc2', 'date', '2026-Q4', 'siliconangle-taalas-hc1', 'Feb 2026 roadmap: HC2 in winter 2026. No shipment found as of 2026-12-15.')
N['taalas-hc2']['summary'] = "Second-generation hardwired chip with FP4 weights, up to ~20B parameters per chip."
N['taalas-hc2']['caveat'] = "Not shipped as of 2026-12-15 in sources checked; roadmap dates have slipped before."
for k in ['bitcos','unlimited-svg','nano-banana-3']: N[k]['verified_on'] = None  # primary-sourced but not rechecked this pass

# --- new nodes
def add(**k):
    k.setdefault('metrics', []); k.setdefault('actors', []); k['verified_on'] = TODAY
    d['nodes'].append(k); N[k['id']] = k
add(id="nvidia-groq-deal", lane="sram", label="Nvidia licenses Groq tech", date="2025-12", date_precision="month", date_status="confirmed", kind="event", actors=["NVIDIA","Groq"], summary="About $20B deal to license Groq's inference technology and hire its leadership.", sources=["converge-groq"])
add(id="amd-taalas-close", lane="hardwired", label="AMD closes Taalas deal", date="2026-11-17", date_precision="day", date_status="confirmed", kind="event", actors=["AMD","Taalas"], summary="Acquisition completed; Taalas tech goes into AMD's accelerator roadmap.", sources=["tpu-amd-taalas-close"])
add(id="qualcomm-ai250", lane="lpddr", label="Qualcomm AI250", date="2027", date_precision="year", date_status="expected", kind="expected", actors=["Qualcomm"], summary="Near-memory compute with LPDDR; >10x effective bandwidth claimed.", sources=["qualcomm-ai200-pr"], supply_chain={"avoids_hbm": True, "memory": "LPDDR, near-memory compute"})

# --- edges
E = {e['id'] for e in d['edges']}
def edge(f, t, typ, note=None, sources=None):
    i = f"{f}--{typ}--{t}"
    if i in E: return
    e = dict(id=i, **{'from': f}, to=t, type=typ)
    if note: e['note'] = note
    if sources: e['sources'] = sources
    d['edges'].append(e); E.add(i)
edge('dflash', 'dspark', 'builds_on', 'DSpark extends DFlash block drafting', ['vllm-dspark'])
edge('dspark', 'deepinfer', 'combines', 'DeepInfer ships DSpark speculative decoding')
edge('mla', 'deepinfer', 'combines', 'FlashMLA kernels included')
edge('nvidia-groq-deal', 'groq-3', 'enables')
edge('amd-taalas', 'amd-taalas-close', 'builds_on')
edge('qualcomm', 'qualcomm-ai250', 'builds_on')
edge('groq-cerebras', 'trainium3sr', 'builds_on', 'SRAM-first decode')
edge('dflash', 'ap-diffusion-sram', 'would_combine', 'The block-diffusion drafter itself')
N['ap-diffusion-sram']['combines'].append('dflash')
edge('trainium3sr', 'ap-split-supply', 'realizes', 'Partial, and before the node was written: HBM prefill + SRAM decode, but one vendor', ['aboutamazon-trn3sr'])
edge('bitcpm', 'ap-ternary-lpddr', 'would_combine', 'Ternary models from the domestic stack')
N['ap-ternary-lpddr']['combines'].append('bitcpm')

# frontier notes
N['ap-split-supply']['caveat'] = "Already partly true when written: Nvidia's Groq 3 LPX racks (Mar 2026) and Trainium3SR (Dec 2026) split prefill and decode across memory types, each within one vendor."
N['ap-raster-vector']['caveat'] = "Nano Banana 3 already outputs layered SVG as a hosted product; the open question is an open, local model."
N['ap-ternary-lpddr']['caveat'] = "Against FP4, which LPDDR cards already support, ternary saves roughly 2.5x, not 8–10x."
N['ap-ternary-lpddr']['why_now'] = N['ap-ternary-lpddr']['summary'] = "About 2.5x fewer bytes per weight than FP4 (8–10x vs BF16) could offset LPDDR's lower bandwidth."

# story
for b in d['story']:
    if b['id']=='beat-4': b['focus_nodes'].append('nvidia-groq-deal')
    if b['id']=='beat-6': b['focus_nodes'] += ['amd-taalas-close','trainium3sr','dspark']; b['focus_edges'].append('dflash--builds_on--dspark')
    if b['id']=='beat-7': b['focus_edges'] = ['trainium3sr--realizes--ap-split-supply']
    b.setdefault('duration_s', 12)

# --- predictions
P = lambda **k: k
def crit(*texts): return [dict(id=f"c{i+1}", text=t, met=None) for i, t in enumerate(texts)]
base = dict(made_on=TODAY, author="Paul", drafted_by="Claude", status="open", resolved_on=None, resolution_note=None, evidence=[], supersedes=None, likelihood=None)
preds = [
 dict(id="p-hardwired-hybrid", nodes=["ap-hardwired-hybrid","taalas-hc2","msa2"], check_by="2028-12-31",
   claim="A chip with model weights fixed in silicon will ship running a model whose attention is sparse or whose KV cache is compressed at least 4x, with no HBM.",
   criteria=crit("A weights-in-silicon chip (mask ROM or metal-layer weights) is generally available or in paid preview.",
                 "The hardwired model uses sparse attention (top-k or block selection) or a KV cache at least 4x smaller per token than a GQA baseline of the same size.",
                 "The package has no HBM.",
                 "The vendor documents a context of at least 128K tokens served from on-chip or on-package memory.")),
 dict(id="p-ternary-lpddr", nodes=["ap-ternary-lpddr","bitcos","intel-crescent","bitcpm"], check_by="2028-12-31",
   claim="A natively ternary model of at least 30B parameters will run on an HBM-free LPDDR accelerator, decoding at least 1.5x faster than an FP4 model of similar quality on the same card.",
   criteria=crit("A model with at least 30B parameters trained natively with ternary weights is publicly released.",
                 "It is served on an HBM-free LPDDR or GDDR accelerator (e.g. Crescent Island, Qualcomm AI200/AI250, Positron, d-Matrix).",
                 "A published benchmark on the same card shows at least 1.5x decode tokens/s versus an FP4 model of comparable benchmark quality.")),
 dict(id="p-diffusion-sram", nodes=["ap-diffusion-sram","dflash","dspark","groq-3"], check_by="2027-12-31",
   claim="A parallel drafter (block-diffusion or semi-autoregressive) will be offered in production on an SRAM-first decode chip, with a published speedup over the same chip without it.",
   criteria=crit("A DFlash- or DSpark-style parallel drafter runs in a production or paid-preview service.",
                 "The service decodes on an SRAM-first chip (Groq/Nvidia LPU, Cerebras, Trainium3SR's SRAM chip or similar).",
                 "The operator publishes a speedup versus the same hardware without speculative decoding.")),
 dict(id="p-split-supply", nodes=["ap-split-supply","deepinfer","groq-3","trainium3sr"], check_by="2028-06-30",
   claim="A production service on Chinese domestic hardware will run prefill on Ascend chips with HBM and decode on an HBM-free domestic chip.",
   criteria=crit("A production service publicly documents prefill and decode for the same requests running on different chips.",
                 "Prefill runs on Huawei Ascend hardware.",
                 "Decode runs on a domestic Chinese chip with no HBM (SRAM- or LPDDR-based).")),
 dict(id="p-pixel-memory", nodes=["ap-pixel-memory","vtc-r1","deepseek-ocr","optical-critique"], check_by="2028-12-31",
   claim="A shipping model API or widely used agent framework will store older context as rendered images, with at least 5x fewer tokens and no more than a small quality loss.",
   criteria=crit("A production API or agent framework (not only a paper) offers image-rendered context or memory as a documented feature.",
                 "Its documentation or an independent evaluation reports at least 5x fewer tokens than the text it replaces.",
                 "A long-context benchmark shows a quality loss of 3 points or less versus the text baseline.")),
 dict(id="p-raster-vector", nodes=["ap-raster-vector","unlimited-svg","nano-banana-3"], check_by="2027-12-31",
   claim="An open-weight model will turn photos into layered, editable SVG and run locally on non-NVIDIA hardware.",
   criteria=crit("An open-weight model converts raster photos to SVG with separate named layers or groups.",
                 "It runs on Apple silicon, AMD GPUs or CPU without NVIDIA hardware, per its documentation or a reproducible report.")),
 dict(id="p-slot-memory", nodes=["slot-memory"], check_by="2028-12-31",
   claim="A shipping inference accelerator will use a memory type other than HBM, GDDR, LPDDR/DDR, SRAM or mask ROM for model weights or KV cache.",
   criteria=crit("The memory type is not HBM, GDDR, LPDDR/DDR, SRAM or mask ROM (for example high-bandwidth flash or MRAM).",
                 "The accelerator is generally available or in paid preview.")),
 dict(id="p-slot-math", nodes=["slot-math"], check_by="2028-12-31",
   claim="A layer type or training method that fits none of this map's lanes as of 2026-12-15 will appear in at least two open-weight models of 30B+ parameters from different labs.",
   criteria=crit("The technique is not described by any lane's question on this map as of 2026-12-15.",
                 "At least two open-weight models of 30B+ total parameters, from different organizations, use it.")),
 dict(id="p-slot-entrant", nodes=["slot-entrant"], check_by="2028-12-31",
   claim="A company founded after 2024-01-01 and not on this map will ship an inference accelerator in general availability with a named cloud or hyperscaler customer.",
   criteria=crit("The company was founded after 2024-01-01 and is not an actor on this map as of 2026-12-15.",
                 "Its inference accelerator is generally available.",
                 "At least one cloud provider or hyperscaler is a named customer."))
]
d['predictions'] = [{**base, **p} for p in preds]
for p in d['predictions']:
    for nid in p['nodes']: N[nid].setdefault('predictions', []).append(p['id'])
# reorder keys: put predictions before sources
order = ['schema_version','meta','time','vocab','families','lanes','nodes','edges','story','predictions','sources']
d['vocab']['prediction_status'] = {"open":"Not yet resolved","confirmed":"All criteria met","refuted":"Check-by passed or a criterion failed","partial":"Some criteria met by check-by","withdrawn":"Retracted or superseded"}
d['vocab']['edge_type']['realizes'] = "A real node that fulfils (fully or partly) an open slot or adjacent-possible node"
d = {k: d[k] for k in order}
json.dump(d, open(out,'w',encoding='utf-8'), indent=2, ensure_ascii=False)
print(len(d['nodes']), len(d['edges']), len(d['predictions']), len(d['sources']))
