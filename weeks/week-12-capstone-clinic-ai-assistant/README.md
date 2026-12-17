# Week 12: Capstone: Clinic AI Receptionist for DocBook

**Goal:** One flagship project that combines everything, built on your live DocBook platform.

> A pharmacy front desk that never sleeps: it answers questions, books appointments, and passes anything clinical to a human.

## Lessons

- [ ] **Day 67: Design.** Requirements, safety rules, architecture diagram.  
  *Build & commit:* design.md + diagram.
- [ ] **Day 68: Tools over the DocBook API.** Search doctors, list specialties, read available slots (read-only).  
  *Build & commit:* Tool functions with tests.
- [ ] **Day 69: Conversation & hand-over.** Conversation state, clear hand-over to staff for clinical questions.  
  *Build & commit:* Working chat in the terminal.
- [ ] **Day 70: Automation.** n8n confirmation and staff notification.  
  *Build & commit:* Workflow JSON committed.
- [ ] **Day 71: Evals, tracing, hardening.** Reuse Weeks 8 and 10.  
  *Build & commit:* CI evals green; checklist ticked.
- [ ] **Day 72: Launch.** Demo video, README, LinkedIn post, add to CV and portfolio.  
  *Build & commit:* v1.0 release tag on GitHub.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: DocBook AI receptionist

A chat assistant that answers questions about doctors, specialties and hours from the DocBook public API (RAG + tools), helps a patient find a slot, and hands over to clinic staff for anything clinical. n8n sends confirmations; tracing and evals run in CI; the data-protection checklist is applied.

**Done when:** Live demo, architecture diagram, eval results, 2-minute video, and a LinkedIn launch post.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
