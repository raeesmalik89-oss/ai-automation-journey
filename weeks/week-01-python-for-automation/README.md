# Week 1: Python for Automation

**Goal:** Write small, reliable scripts that read files, call web APIs and survive errors.

> A script is a standard operating procedure (SOP) for the computer: the same steps, in the same order, every time, with a written record.

## Lessons

- [ ] **Day 1: Python setup & virtual environments.** Install Python 3.12, create a venv, pip install, requirements.txt. Why each project gets its own environment.  
  *Build & commit:* Create the week folder, a venv and requirements.txt; commit a hello script.
- [ ] **Day 2: Files: CSV and JSON.** Read and write CSV with csv/pandas and JSON with json. Encoding (UTF-8), headers, missing values.  
  *Build & commit:* Script that converts a sample medicine price list CSV into clean JSON.
- [ ] **Day 3: Calling web APIs with requests.** HTTP GET, query parameters, status codes, JSON responses. Read the openFDA drug label docs.  
  *Build & commit:* Fetch one drug label from openFDA by brand name and print its warnings section.
- [ ] **Day 4: Secrets & configuration.** .env files, python-dotenv, environment variables. Never commit keys; .gitignore.  
  *Build & commit:* Move settings to .env, add .env.example and .gitignore; commit without secrets.
- [ ] **Day 5: Errors, retries & logging.** try/except, timeouts, retry with backoff, the logging module, log levels.  
  *Build & commit:* Add timeout, 3 retries and a log file to the fetcher.
- [ ] **Day 6: Command-line tools.** argparse, exit codes, --help text. Packaging a script others can run.  
  *Build & commit:* Finish the drug-label fetcher with --drug and --out options; write its README.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Drug-label fetcher

A command-line tool that fetches a drug label from the public openFDA API (api.fda.gov/drug/label.json), saves the key sections (indications, warnings, dosage) as clean JSON and CSV, and logs every request.

**Done when:** README with usage, sample output files, and a screenshot of a run.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
