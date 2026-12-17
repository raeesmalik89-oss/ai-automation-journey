# Week 8: LLM Apps in Production (AIOps for AI)

**Goal:** Apply your AIOps strengths to AI apps: tests, monitoring, cost and reliability.

> Pharmacovigilance for software: you keep watching after release and report problems early.

## Lessons

- [ ] **Day 43: Testing LLM apps.** Unit tests for code, fixed-answer tests, mocking the model.  
  *Build & commit:* pytest suite with the model mocked.
- [ ] **Day 44: Evals in CI.** Running a small eval set on every push; failing on regressions.  
  *Build & commit:* GitHub Actions workflow that runs evals.
- [ ] **Day 45: Tracing & metrics.** Langfuse or OpenTelemetry: traces, latency, tokens.  
  *Build & commit:* Traces for every question.
- [ ] **Day 46: Cost control.** Budgets, caching, smaller models for easy steps.  
  *Build & commit:* Cost report per 100 questions.
- [ ] **Day 47: Reliability.** Timeouts, fallbacks, provider outages, graceful errors.  
  *Build & commit:* Fallback model + friendly error message.
- [ ] **Day 48: Dashboard & write-up.** Grafana or a simple HTML report; what to alert on.  
  *Build & commit:* Dashboard screenshot + README section.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Observability for the RAG app

Add automated tests, an evaluation run in GitHub Actions, prompt versioning, response caching and tracing (Langfuse or OpenTelemetry) to the Week 6 app, plus a dashboard of latency, cost and refusal rate.

**Done when:** CI badge, dashboard screenshot, and a "how I monitor LLM apps" section in README.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
