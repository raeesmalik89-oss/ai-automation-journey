# Week 5: Business Automations Clients Pay For

**Goal:** Package the automations small clinics and businesses actually buy.

> Like a pharmacy's repeat-prescription service: the value is that nothing falls through the cracks, not the technology.

## Lessons

- [ ] **Day 25: Mapping a client process.** Interview questions, current vs future process, where time is lost.  
  *Build & commit:* process-map.md for a fictional clinic front desk.
- [ ] **Day 26: CRM basics.** Contacts, deals, pipelines; HubSpot free API or a Sheets CRM.  
  *Build & commit:* Create contacts from form submissions automatically.
- [ ] **Day 27: Messaging channels.** Email deliverability basics, WhatsApp/SMS providers and their costs; what works from Pakistan.  
  *Build & commit:* Notes comparing channels + a working email step.
- [ ] **Day 28: Chaining your API into n8n.** HTTP Request node, auth headers, handling slow responses.  
  *Build & commit:* Call /intake from n8n and route by category.
- [ ] **Day 29: Monitoring an automation.** Execution logs, alerts, daily summary email.  
  *Build & commit:* Daily summary of processed leads.
- [ ] **Day 30: Write the case study.** Problem, solution, result, screenshots; how freelancers present work.  
  *Build & commit:* case-study.md ready to paste into Upwork/Fiverr.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Lead intake to follow-up

Website form → your Week 3 classifier → CRM record (HubSpot free tier or a Google Sheet CRM) → personalised follow-up email → Slack/email alert to staff. Works end to end with test data.

**Done when:** Workflow JSON, a before/after process diagram, and a one-page case study written for a client.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
