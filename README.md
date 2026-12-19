# AI Automation Journey

**Muhammad Raees**, Pharmacist (Pharm-D) learning to build AI automations for healthcare, one day at a time.
[Portfolio](https://muhammad-raees.netlify.app) · [ORCID](https://orcid.org/0009-0007-0040-8830) · [Google Scholar](https://scholar.google.com/citations?user=bKTcKCIAAAAJ) · [LinkedIn](https://linkedin.com/in/muhammad-raees081489)

This repository is my public learning log: **12 weeks, 72 lessons, 12 portfolio projects**.
Every lesson day ends with a commit: a short log in `daily/` and working code in the week's folder.

## Progress

| Week | Topic | Project | Status |
|---|---|---|---|
| 1 | [Python for Automation](weeks/week-01-python-for-automation/) | Drug-label fetcher | 🟨 In progress |
| 2 | [Large Language Model APIs](weeks/week-02-llm-apis/) | Drug-label summariser | ⬜ Not started |
| 3 | [Your Own APIs, Webhooks & Deployment](weeks/week-03-apis-webhooks-deploy/) | Intake classifier API | ⬜ Not started |
| 4 | [Workflow Automation with n8n](weeks/week-04-n8n-workflows/) | Clinic appointment reminder | ⬜ Not started |
| 5 | [Business Automations Clients Pay For](weeks/week-05-business-automations/) | Lead intake to follow-up | ⬜ Not started |
| 6 | [Embeddings, Vector Search & RAG](weeks/week-06-rag-embeddings/) | Drug-label Q&A with citations | ⬜ Not started |
| 7 | [AI Agents & Tool Use](weeks/week-07-ai-agents/) | Pharmacist review assistant | ⬜ Not started |
| 8 | [LLM Apps in Production (AIOps for AI)](weeks/week-08-llm-in-production/) | Observability for the RAG app | ⬜ Not started |
| 9 | [Health Data Standards: FHIR & Synthetic Data](weeks/week-09-health-data-fhir/) | FHIR patient summary | ⬜ Not started |
| 10 | [Privacy, Security & Compliance (US and Norway)](weeks/week-10-privacy-compliance/) | Patient-data protection kit | ⬜ Not started |
| 11 | [Portfolio, Gigs & Getting Clients](weeks/week-11-portfolio-and-selling/) | Portfolio relaunch | ⬜ Not started |
| 12 | [Capstone: Clinic AI Receptionist for DocBook](weeks/week-12-capstone-clinic-ai-assistant/) | DocBook AI receptionist | ⬜ Not started |

Status key: ⬜ Not started · 🟨 In progress · ✅ Done (change the emoji in this table every Sunday).

## How this repo works

- `ROADMAP.md`: all 72 lessons, week by week.
- `weeks/`: one folder per week with the lessons, the project brief and the code.
- `daily/`: one short log per day (what I learned, what I built, what blocked me). Create today's log with `./scripts/new-day.sh`.
- `templates/`: the daily and weekly-review templates.

## Rules I follow

1. **No real patient data, ever.** Only public data (openFDA), synthetic data (Synthea) or made-up test records.
2. **No secrets in git.** Keys live in `.env`, which is ignored; `.env.example` shows the names only.
3. **Commit every lesson day**, even if it is small.
4. **Sunday = review**: update this table, write the weekly review, post one LinkedIn update.
