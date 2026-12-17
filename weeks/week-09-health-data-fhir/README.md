# Week 9: Health Data Standards: FHIR & Synthetic Data

**Goal:** Speak the health-sector data language that US and Norwegian employers use.

> FHIR is a standard prescription form: every hospital fills the same boxes, so any system can read it.

## Lessons

- [ ] **Day 49: Health IT landscape.** EHRs, HL7 v2, CDA, FHIR; why interoperability matters.  
  *Build & commit:* Notes + a diagram of how data moves in a hospital.
- [ ] **Day 50: FHIR resources.** Patient, Observation, Condition, MedicationRequest; JSON format.  
  *Build & commit:* Read 5 resources from the HAPI public test server.
- [ ] **Day 51: FHIR search.** Search parameters, _include, paging.  
  *Build & commit:* Fetch all medications for one test patient.
- [ ] **Day 52: Synthetic data with Synthea.** Why never use real patients; generating realistic fake records.  
  *Build & commit:* Generate 20 synthetic patients.
- [ ] **Day 53: Clinical codes.** SNOMED CT, LOINC, RxNorm, ICD-10: what each codes.  
  *Build & commit:* Map codes in your summary to readable names.
- [ ] **Day 54: Clinician summary.** Structured facts first, LLM text second, clearly separated.  
  *Build & commit:* Finish the FHIR patient summary project.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: FHIR patient summary

Generate synthetic patients with Synthea, load them into the public HAPI FHIR test server (or a local one), fetch a patient's conditions and medications through the FHIR API and produce a structured summary for a clinician, with an LLM-written plain-language section clearly labelled.

**Done when:** Sample FHIR queries, summary output, and a "synthetic data only" note.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
