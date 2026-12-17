# Week 2: Large Language Model APIs

**Goal:** Call Claude/OpenAI APIs safely, get structured answers and control cost.

> A prompt is a prescription: the clearer the order (drug, dose, route, duration), the fewer dispensing errors.

## Lessons

- [ ] **Day 7: How LLMs work (enough to use them).** Tokens, context window, temperature, why models hallucinate. Read the Anthropic API getting-started docs.  
  *Build & commit:* Notes file in your own words + first API call script.
- [ ] **Day 8: Prompt design.** System vs user messages, role, task, constraints, examples (few-shot). Prompt versioning.  
  *Build & commit:* prompts/ folder with v1 and v2 of a summarise prompt; compare outputs.
- [ ] **Day 9: Structured output.** Ask for JSON, validate it with pydantic, retry when invalid.  
  *Build & commit:* Summariser returns validated JSON with fields uses/warnings/side_effects/source.
- [ ] **Day 10: Tool (function) calling.** Let the model request a tool; your code runs it and returns the result.  
  *Build & commit:* Give the model a get_drug_label tool that calls your Week 1 fetcher.
- [ ] **Day 11: Cost, limits & caching.** Token counting, rate limits, caching identical requests, choosing model size.  
  *Build & commit:* Log tokens and cost per call; add a simple file cache.
- [ ] **Day 12: Evaluating answers.** Golden examples, checking facts against the source, writing an eval table.  
  *Build & commit:* eval.md: 5 drugs, model output vs label, pass/fail with reasons.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Drug-label summariser

Feed an openFDA label to an LLM and return a structured JSON summary (uses, key warnings, common side effects) for pharmacist review, with a visible "not medical advice" note and the source link.

**Done when:** Five example outputs, token cost per run, and a short evaluation table comparing summaries with the label.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
