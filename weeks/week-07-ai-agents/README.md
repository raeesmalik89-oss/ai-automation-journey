# Week 7: AI Agents & Tool Use

**Goal:** Build agents that plan, call tools and stop safely, with a human in the loop.

> An agent is a pharmacy technician with a checklist: it can prepare, look up and draft, but the pharmacist signs off.

## Lessons

- [ ] **Day 37: Agent loop.** Think → act → observe; stopping conditions; maximum steps.  
  *Build & commit:* Minimal agent loop with one tool.
- [ ] **Day 38: Multiple tools.** Tool descriptions, choosing tools, passing results back.  
  *Build & commit:* Agent with label lookup + RAG search tools.
- [ ] **Day 39: Model Context Protocol (MCP).** What MCP is; exposing your tools as an MCP server.  
  *Build & commit:* Small MCP server that exposes the label tool.
- [ ] **Day 40: Guardrails.** Input/output checks, banned actions, PII scrubbing.  
  *Build & commit:* Block patient identifiers; refuse dosing advice.
- [ ] **Day 41: Human in the loop.** Draft → approve → act; storing approvals.  
  *Build & commit:* Approval step before any note is saved as final.
- [ ] **Day 42: Tracing agent runs.** Logging each step, cost per run, replaying failures.  
  *Build & commit:* JSON trace per run + a short write-up.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Pharmacist review assistant

An agent that takes a list of medicines, looks up each label (Week 1), searches your RAG store (Week 6) and drafts a review note highlighting label warnings for a pharmacist to approve. It never sends anything to patients and logs every tool call.

**Done when:** Trace logs of 3 runs, the approval step, and a safety section in README.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
