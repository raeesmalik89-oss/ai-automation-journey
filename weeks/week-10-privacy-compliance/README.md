# Week 10: Privacy, Security & Compliance (US and Norway)

**Goal:** Answer the first question every healthcare client asks: how do you protect patient data?

> Like controlled-drug handling: locked storage, a register of every movement, and only authorised hands.

## Lessons

- [ ] **Day 55: HIPAA essentials.** PHI, covered entities, business associates, BAAs; offshore work is allowed with safeguards.  
  *Build & commit:* hipaa-notes.md in your own words.
- [ ] **Day 56: GDPR & Norway.** Lawful basis, data processing agreements, Norway's health data rules (Normen) at overview level.  
  *Build & commit:* gdpr-norway-notes.md.
- [ ] **Day 57: De-identification.** Removing identifiers, pseudonymisation, why synthetic data is safest.  
  *Build & commit:* Script that strips identifiers from a sample record.
- [ ] **Day 58: Security controls.** Encryption at rest/in transit, RBAC, audit logs, secrets management (reuse DocBook patterns).  
  *Build & commit:* Add an audit log to one earlier project.
- [ ] **Day 59: AI-specific risks.** Prompt injection, data leaking into prompts, vendor data retention.  
  *Build & commit:* Prompt-injection tests for the Week 7 agent.
- [ ] **Day 60: Publish the kit.** Write the page and checklist; link from proposals.  
  *Build & commit:* Commit checklist + page draft for your portfolio.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Patient-data protection kit

A public page "How I protect patient data" plus a checklist you apply to every project: encryption, access control, audit logs, data minimisation, synthetic test data, secrets handling, and when a client must sign a HIPAA BAA or a GDPR data processing agreement.

**Done when:** The page on your portfolio, the checklist in the repo, and one earlier project hardened against it.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
