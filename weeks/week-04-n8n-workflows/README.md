# Week 4: Workflow Automation with n8n

**Goal:** Build visual workflows that connect forms, sheets, email and AI, the way clients buy them.

> A workflow is a dispensing pathway: prescription received → checked → prepared → labelled → handed over, with a step for every exception.

## Lessons

- [ ] **Day 19: n8n concepts & self-hosting.** Nodes, triggers, executions. Run n8n locally with Docker.  
  *Build & commit:* docker-compose.yml for n8n; first manual-trigger workflow.
- [ ] **Day 20: Triggers & schedules.** Cron/schedule trigger, webhook trigger, manual runs.  
  *Build & commit:* Workflow that runs every morning and writes a timestamp to a sheet.
- [ ] **Day 21: Google Sheets & Gmail nodes.** OAuth credentials, reading rows, sending email, test accounts.  
  *Build & commit:* Read appointments from a sheet and send a test email.
- [ ] **Day 22: AI nodes in n8n.** Calling an LLM from n8n; passing data between nodes; expressions.  
  *Build & commit:* Generate the reminder text with the LLM node.
- [ ] **Day 23: Error handling.** Error workflow, retries, IF/Switch nodes, notifying yourself on failure.  
  *Build & commit:* Add an error workflow that emails you with the failed row.
- [ ] **Day 24: Export, version & document.** Export workflow JSON (no credentials), README, Loom demo.  
  *Build & commit:* Commit the workflow JSON, diagram and demo link.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Clinic appointment reminder

An n8n workflow that reads tomorrow's appointments from a Google Sheet, writes a friendly reminder with an LLM, emails each patient (test addresses only) and logs results back to the sheet. Includes an error workflow.

**Done when:** Exported workflow JSON in the repo, a 60-second Loom video, and a diagram.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
