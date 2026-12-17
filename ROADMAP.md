# 12-Week AI Automation Roadmap

Daily rhythm (about 2–3 hours): 30 min concept → 90 min build → 15 min log & commit → 15 min notes for LinkedIn.
Mon–Sat are lesson days; Sunday is review.

## Week 1: Python for Automation
*Phase: Foundations*

**Goal:** Write small, reliable scripts that read files, call web APIs and survive errors.
**Pharmacy analogy:** A script is a standard operating procedure (SOP) for the computer: the same steps, in the same order, every time, with a written record.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 1 | Python setup & virtual environments | Install Python 3.12, create a venv, pip install, requirements.txt. Why each project gets its own environment. | Create the week folder, a venv and requirements.txt; commit a hello script. |
| 2 | Files: CSV and JSON | Read and write CSV with csv/pandas and JSON with json. Encoding (UTF-8), headers, missing values. | Script that converts a sample medicine price list CSV into clean JSON. |
| 3 | Calling web APIs with requests | HTTP GET, query parameters, status codes, JSON responses. Read the openFDA drug label docs. | Fetch one drug label from openFDA by brand name and print its warnings section. |
| 4 | Secrets & configuration | .env files, python-dotenv, environment variables. Never commit keys; .gitignore. | Move settings to .env, add .env.example and .gitignore; commit without secrets. |
| 5 | Errors, retries & logging | try/except, timeouts, retry with backoff, the logging module, log levels. | Add timeout, 3 retries and a log file to the fetcher. |
| 6 | Command-line tools | argparse, exit codes, --help text. Packaging a script others can run. | Finish the drug-label fetcher with --drug and --out options; write its README. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Drug-label fetcher.** A command-line tool that fetches a drug label from the public openFDA API (api.fda.gov/drug/label.json), saves the key sections (indications, warnings, dosage) as clean JSON and CSV, and logs every request.
**Portfolio proof:** README with usage, sample output files, and a screenshot of a run.

## Week 2: Large Language Model APIs
*Phase: Foundations*

**Goal:** Call Claude/OpenAI APIs safely, get structured answers and control cost.
**Pharmacy analogy:** A prompt is a prescription: the clearer the order (drug, dose, route, duration), the fewer dispensing errors.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 7 | How LLMs work (enough to use them) | Tokens, context window, temperature, why models hallucinate. Read the Anthropic API getting-started docs. | Notes file in your own words + first API call script. |
| 8 | Prompt design | System vs user messages, role, task, constraints, examples (few-shot). Prompt versioning. | prompts/ folder with v1 and v2 of a summarise prompt; compare outputs. |
| 9 | Structured output | Ask for JSON, validate it with pydantic, retry when invalid. | Summariser returns validated JSON with fields uses/warnings/side_effects/source. |
| 10 | Tool (function) calling | Let the model request a tool; your code runs it and returns the result. | Give the model a get_drug_label tool that calls your Week 1 fetcher. |
| 11 | Cost, limits & caching | Token counting, rate limits, caching identical requests, choosing model size. | Log tokens and cost per call; add a simple file cache. |
| 12 | Evaluating answers | Golden examples, checking facts against the source, writing an eval table. | eval.md: 5 drugs, model output vs label, pass/fail with reasons. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Drug-label summariser.** Feed an openFDA label to an LLM and return a structured JSON summary (uses, key warnings, common side effects) for pharmacist review, with a visible "not medical advice" note and the source link.
**Portfolio proof:** Five example outputs, token cost per run, and a short evaluation table comparing summaries with the label.

## Week 3: Your Own APIs, Webhooks & Deployment
*Phase: Foundations*

**Goal:** Turn a script into a small web service other tools can call.
**Pharmacy analogy:** An API is the pharmacy counter window: requests come in on a fixed form, answers go out on a fixed label.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 13 | FastAPI basics | Routes, path/query parameters, request/response models, automatic docs at /docs. | Hello API with a /health route. |
| 14 | Webhooks | What a webhook is, POST bodies, verifying the sender, idempotency. | POST /intake that validates the body and echoes it back. |
| 15 | Authentication with API keys | Header-based keys, storing hashed keys, rate limiting basics. | Require X-API-Key; reject others with 401. |
| 16 | Add the LLM | Call the Week 2 code from the API; timeouts so the API never hangs. | /intake returns a category and confidence from the model. |
| 17 | Docker | Dockerfile, image, container, ports, environment variables in containers. | Dockerfile; run the API locally in Docker. |
| 18 | Deploy to Render | Connect GitHub, set env vars, free-tier sleep (cold starts), logs. | Deploy; add the live URL and curl examples to README. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Intake classifier API.** A FastAPI service with a POST /intake webhook that receives a contact-form message, uses the LLM to classify it (appointment, prescription refill, billing, other) and returns JSON. Protected by an API key, containerised and deployed to Render.
**Portfolio proof:** Live URL, OpenAPI docs page screenshot, curl examples in README.

## Week 4: Workflow Automation with n8n
*Phase: No-code automation*

**Goal:** Build visual workflows that connect forms, sheets, email and AI, the way clients buy them.
**Pharmacy analogy:** A workflow is a dispensing pathway: prescription received → checked → prepared → labelled → handed over, with a step for every exception.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 19 | n8n concepts & self-hosting | Nodes, triggers, executions. Run n8n locally with Docker. | docker-compose.yml for n8n; first manual-trigger workflow. |
| 20 | Triggers & schedules | Cron/schedule trigger, webhook trigger, manual runs. | Workflow that runs every morning and writes a timestamp to a sheet. |
| 21 | Google Sheets & Gmail nodes | OAuth credentials, reading rows, sending email, test accounts. | Read appointments from a sheet and send a test email. |
| 22 | AI nodes in n8n | Calling an LLM from n8n; passing data between nodes; expressions. | Generate the reminder text with the LLM node. |
| 23 | Error handling | Error workflow, retries, IF/Switch nodes, notifying yourself on failure. | Add an error workflow that emails you with the failed row. |
| 24 | Export, version & document | Export workflow JSON (no credentials), README, Loom demo. | Commit the workflow JSON, diagram and demo link. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Clinic appointment reminder.** An n8n workflow that reads tomorrow's appointments from a Google Sheet, writes a friendly reminder with an LLM, emails each patient (test addresses only) and logs results back to the sheet. Includes an error workflow.
**Portfolio proof:** Exported workflow JSON in the repo, a 60-second Loom video, and a diagram.

## Week 5: Business Automations Clients Pay For
*Phase: No-code automation*

**Goal:** Package the automations small clinics and businesses actually buy.
**Pharmacy analogy:** Like a pharmacy's repeat-prescription service: the value is that nothing falls through the cracks, not the technology.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 25 | Mapping a client process | Interview questions, current vs future process, where time is lost. | process-map.md for a fictional clinic front desk. |
| 26 | CRM basics | Contacts, deals, pipelines; HubSpot free API or a Sheets CRM. | Create contacts from form submissions automatically. |
| 27 | Messaging channels | Email deliverability basics, WhatsApp/SMS providers and their costs; what works from Pakistan. | Notes comparing channels + a working email step. |
| 28 | Chaining your API into n8n | HTTP Request node, auth headers, handling slow responses. | Call /intake from n8n and route by category. |
| 29 | Monitoring an automation | Execution logs, alerts, daily summary email. | Daily summary of processed leads. |
| 30 | Write the case study | Problem, solution, result, screenshots; how freelancers present work. | case-study.md ready to paste into Upwork/Fiverr. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Lead intake to follow-up.** Website form → your Week 3 classifier → CRM record (HubSpot free tier or a Google Sheet CRM) → personalised follow-up email → Slack/email alert to staff. Works end to end with test data.
**Portfolio proof:** Workflow JSON, a before/after process diagram, and a one-page case study written for a client.

## Week 6: Embeddings, Vector Search & RAG
*Phase: AI agents & RAG*

**Goal:** Answer questions from your own documents, with citations.
**Pharmacy analogy:** RAG is a pharmacist checking the formulary before answering: look it up first, then answer and cite the page.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 31 | Embeddings | What an embedding is, similarity, choosing an embedding model. | Embed 10 sentences and print the most similar pairs. |
| 32 | Chunking documents | Chunk size, overlap, keeping section titles as metadata. | Chunk 50 drug labels into a JSONL file. |
| 33 | Vector database: pgvector | Install pgvector in Postgres (Docker or Neon), index, similarity query. | Load chunks and embeddings into Postgres. |
| 34 | Retrieval + generation | Top-k search, building the prompt with sources, citation format. | ask.py that answers with [source] citations. |
| 35 | Refusing safely | Thresholds, "I don't know" behaviour, no answer without a source. | Add a refusal when retrieval scores are low. |
| 36 | Measuring retrieval | Hit rate on 20 test questions; what to tune first. | retrieval-eval.md with before/after numbers. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Drug-label Q&A with citations.** Load 50 public openFDA labels, split them into chunks, store embeddings in PostgreSQL with pgvector, and answer questions with the exact label section cited. Refuses when the answer is not in the documents.
**Portfolio proof:** Demo questions with cited answers, retrieval accuracy table, and README.

## Week 7: AI Agents & Tool Use
*Phase: AI agents & RAG*

**Goal:** Build agents that plan, call tools and stop safely, with a human in the loop.
**Pharmacy analogy:** An agent is a pharmacy technician with a checklist: it can prepare, look up and draft, but the pharmacist signs off.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 37 | Agent loop | Think → act → observe; stopping conditions; maximum steps. | Minimal agent loop with one tool. |
| 38 | Multiple tools | Tool descriptions, choosing tools, passing results back. | Agent with label lookup + RAG search tools. |
| 39 | Model Context Protocol (MCP) | What MCP is; exposing your tools as an MCP server. | Small MCP server that exposes the label tool. |
| 40 | Guardrails | Input/output checks, banned actions, PII scrubbing. | Block patient identifiers; refuse dosing advice. |
| 41 | Human in the loop | Draft → approve → act; storing approvals. | Approval step before any note is saved as final. |
| 42 | Tracing agent runs | Logging each step, cost per run, replaying failures. | JSON trace per run + a short write-up. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Pharmacist review assistant.** An agent that takes a list of medicines, looks up each label (Week 1), searches your RAG store (Week 6) and drafts a review note highlighting label warnings for a pharmacist to approve. It never sends anything to patients and logs every tool call.
**Portfolio proof:** Trace logs of 3 runs, the approval step, and a safety section in README.

## Week 8: LLM Apps in Production (AIOps for AI)
*Phase: AI agents & RAG*

**Goal:** Apply your AIOps strengths to AI apps: tests, monitoring, cost and reliability.
**Pharmacy analogy:** Pharmacovigilance for software: you keep watching after release and report problems early.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 43 | Testing LLM apps | Unit tests for code, fixed-answer tests, mocking the model. | pytest suite with the model mocked. |
| 44 | Evals in CI | Running a small eval set on every push; failing on regressions. | GitHub Actions workflow that runs evals. |
| 45 | Tracing & metrics | Langfuse or OpenTelemetry: traces, latency, tokens. | Traces for every question. |
| 46 | Cost control | Budgets, caching, smaller models for easy steps. | Cost report per 100 questions. |
| 47 | Reliability | Timeouts, fallbacks, provider outages, graceful errors. | Fallback model + friendly error message. |
| 48 | Dashboard & write-up | Grafana or a simple HTML report; what to alert on. | Dashboard screenshot + README section. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Observability for the RAG app.** Add automated tests, an evaluation run in GitHub Actions, prompt versioning, response caching and tracing (Langfuse or OpenTelemetry) to the Week 6 app, plus a dashboard of latency, cost and refusal rate.
**Portfolio proof:** CI badge, dashboard screenshot, and a "how I monitor LLM apps" section in README.

## Week 9: Health Data Standards: FHIR & Synthetic Data
*Phase: Healthcare AI*

**Goal:** Speak the health-sector data language that US and Norwegian employers use.
**Pharmacy analogy:** FHIR is a standard prescription form: every hospital fills the same boxes, so any system can read it.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 49 | Health IT landscape | EHRs, HL7 v2, CDA, FHIR; why interoperability matters. | Notes + a diagram of how data moves in a hospital. |
| 50 | FHIR resources | Patient, Observation, Condition, MedicationRequest; JSON format. | Read 5 resources from the HAPI public test server. |
| 51 | FHIR search | Search parameters, _include, paging. | Fetch all medications for one test patient. |
| 52 | Synthetic data with Synthea | Why never use real patients; generating realistic fake records. | Generate 20 synthetic patients. |
| 53 | Clinical codes | SNOMED CT, LOINC, RxNorm, ICD-10: what each codes. | Map codes in your summary to readable names. |
| 54 | Clinician summary | Structured facts first, LLM text second, clearly separated. | Finish the FHIR patient summary project. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: FHIR patient summary.** Generate synthetic patients with Synthea, load them into the public HAPI FHIR test server (or a local one), fetch a patient's conditions and medications through the FHIR API and produce a structured summary for a clinician, with an LLM-written plain-language section clearly labelled.
**Portfolio proof:** Sample FHIR queries, summary output, and a "synthetic data only" note.

## Week 10: Privacy, Security & Compliance (US and Norway)
*Phase: Healthcare AI*

**Goal:** Answer the first question every healthcare client asks: how do you protect patient data?
**Pharmacy analogy:** Like controlled-drug handling: locked storage, a register of every movement, and only authorised hands.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 55 | HIPAA essentials | PHI, covered entities, business associates, BAAs; offshore work is allowed with safeguards. | hipaa-notes.md in your own words. |
| 56 | GDPR & Norway | Lawful basis, data processing agreements, Norway's health data rules (Normen) at overview level. | gdpr-norway-notes.md. |
| 57 | De-identification | Removing identifiers, pseudonymisation, why synthetic data is safest. | Script that strips identifiers from a sample record. |
| 58 | Security controls | Encryption at rest/in transit, RBAC, audit logs, secrets management (reuse DocBook patterns). | Add an audit log to one earlier project. |
| 59 | AI-specific risks | Prompt injection, data leaking into prompts, vendor data retention. | Prompt-injection tests for the Week 7 agent. |
| 60 | Publish the kit | Write the page and checklist; link from proposals. | Commit checklist + page draft for your portfolio. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Patient-data protection kit.** A public page "How I protect patient data" plus a checklist you apply to every project: encryption, access control, audit logs, data minimisation, synthetic test data, secrets handling, and when a client must sign a HIPAA BAA or a GDPR data processing agreement.
**Portfolio proof:** The page on your portfolio, the checklist in the repo, and one earlier project hardened against it.

## Week 11: Portfolio, Gigs & Getting Clients
*Phase: Portfolio & earning*

**Goal:** Turn 10 weeks of work into offers that US and Norwegian clients can buy.
**Pharmacy analogy:** A good case study is a patient counselling session: problem, plan, result, in words the listener understands.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 61 | Choosing your offers | Three packages: clinic automation, AI chatbot/RAG, LLM monitoring. | offers.md with scope and price for each. |
| 62 | Case study 1 | DocBook Islamabad as a case study. | case-studies/docbook.md |
| 63 | Case study 2 & 3 | Automation and RAG case studies with screenshots. | Two more case studies. |
| 64 | Upwork & Fiverr gigs | Titles, descriptions, FAQs, portfolio items. | Gig texts committed; publish them. |
| 65 | Norway & LinkedIn | Brainville profile, Norwegian summary line, LinkedIn Featured section. | Profiles updated; checklist ticked. |
| 66 | Proposal template | A short proposal that links the data-protection page and a Loom demo. | proposal-template.md |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: Portfolio relaunch.** Three case studies (DocBook, appointment-reminder automation, drug-label RAG), updated portfolio site and CV, three Upwork/Fiverr gig descriptions with prices, and a Brainville profile for Norway.
**Portfolio proof:** Live portfolio pages, gig links, and the updated CV in the repo.

## Week 12: Capstone: Clinic AI Receptionist for DocBook
*Phase: Portfolio & earning*

**Goal:** One flagship project that combines everything, built on your live DocBook platform.
**Pharmacy analogy:** A pharmacy front desk that never sleeps: it answers questions, books appointments, and passes anything clinical to a human.

| Day | Concept | Learn | Build & commit |
|---|---|---|---|
| 67 | Design | Requirements, safety rules, architecture diagram. | design.md + diagram. |
| 68 | Tools over the DocBook API | Search doctors, list specialties, read available slots (read-only). | Tool functions with tests. |
| 69 | Conversation & hand-over | Conversation state, clear hand-over to staff for clinical questions. | Working chat in the terminal. |
| 70 | Automation | n8n confirmation and staff notification. | Workflow JSON committed. |
| 71 | Evals, tracing, hardening | Reuse Weeks 8 and 10. | CI evals green; checklist ticked. |
| 72 | Launch | Demo video, README, LinkedIn post, add to CV and portfolio. | v1.0 release tag on GitHub. |
| Sun | Review | Re-read notes, fix what broke, update README progress | `weekly-review.md` + LinkedIn post |

**Week project: DocBook AI receptionist.** A chat assistant that answers questions about doctors, specialties and hours from the DocBook public API (RAG + tools), helps a patient find a slot, and hands over to clinic staff for anything clinical. n8n sends confirmations; tracing and evals run in CI; the data-protection checklist is applied.
**Portfolio proof:** Live demo, architecture diagram, eval results, 2-minute video, and a LinkedIn launch post.
