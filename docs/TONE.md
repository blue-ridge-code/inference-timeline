# Tone profile — How inference gets cheaper

> The `language-persona` skill enforces this profile on everything the project produces.
> Component voice guides under `docs/agents/voice/` are set to their median defaults; a
> full A1–B3 workshop is an optional later task.

## Audience

Technically literate readers who follow AI infrastructure: engineers, analysts and
investors. They know what a GPU and a language model are. They may not know terms like
MLA, LPDDR or speculative decoding, so a term is defined once when it first appears.

## Target tone

Plain, precise, skeptical.

## Anti-tone

Hype, breathless, salesy. No "revolutionary", "game-changing", "unprecedented", or "the
future of".

## Register dials

| Dial | Setting (1–5) | Notes |
|---|---|---|
| Formality | 3 | Neutral, readable |
| Technicality | 3 | Domain terms allowed, defined on first use |
| Warmth | 2 | Detached; the evidence carries the piece |

## Persuasion rules

The site argues a thesis, so it states its limits next to it. For example, the thesis
holds for decode at small batch; prefill and large-batch serving are compute-bound.
Persuade with sourced facts, not adjectives.

## Technical guardrails

- Every number has a unit and a basis (`vendor claim`, `authors' claim`, `reported`,
  `measured`).
- One term per concept: "node", "lane", "family", "edge", "prediction", "frontier". Don't
  drift into synonyms such as "item", "track" or "forecast".
- "Forecast" is reserved for sourced probabilities. Placeholders are never called
  forecasts.

## Project avoid-list additions

- Unsourced probabilities or likelihood words presented as estimates ("likely", "almost
  certainly") in data or predictions
- Calling a vendor claim a result
- "Breakthrough", "revolutionary", "game-changing"

## Examples (before → after)

- "Mercury 2 is a breakthrough reasoning model running at 1,000 tokens/s." →
  "Mercury 2: reasoning diffusion LLM, about 1,000 tokens/s (vendor claim)."
- "Ternary weights will almost certainly replace FP4 on LPDDR cards." →
  "Ternary weights use about 2.5x fewer bytes than FP4; see prediction
  `p-ternary-lpddr`."
