# Week 3: Your Own APIs, Webhooks & Deployment

**Goal:** Turn a script into a small web service other tools can call.

> An API is the pharmacy counter window: requests come in on a fixed form, answers go out on a fixed label.

## Lessons

- [ ] **Day 13: FastAPI basics.** Routes, path/query parameters, request/response models, automatic docs at /docs.  
  *Build & commit:* Hello API with a /health route.
- [ ] **Day 14: Webhooks.** What a webhook is, POST bodies, verifying the sender, idempotency.  
  *Build & commit:* POST /intake that validates the body and echoes it back.
- [ ] **Day 15: Authentication with API keys.** Header-based keys, storing hashed keys, rate limiting basics.  
  *Build & commit:* Require X-API-Key; reject others with 401.
- [ ] **Day 16: Add the LLM.** Call the Week 2 code from the API; timeouts so the API never hangs.  
  *Build & commit:* /intake returns a category and confidence from the model.
- [ ] **Day 17: Docker.** Dockerfile, image, container, ports, environment variables in containers.  
  *Build & commit:* Dockerfile; run the API locally in Docker.
- [ ] **Day 18: Deploy to Render.** Connect GitHub, set env vars, free-tier sleep (cold starts), logs.  
  *Build & commit:* Deploy; add the live URL and curl examples to README.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Intake classifier API

A FastAPI service with a POST /intake webhook that receives a contact-form message, uses the LLM to classify it (appointment, prescription refill, billing, other) and returns JSON. Protected by an API key, containerised and deployed to Render.

**Done when:** Live URL, OpenAPI docs page screenshot, curl examples in README.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
