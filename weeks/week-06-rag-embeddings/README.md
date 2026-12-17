# Week 6: Embeddings, Vector Search & RAG

**Goal:** Answer questions from your own documents, with citations.

> RAG is a pharmacist checking the formulary before answering: look it up first, then answer and cite the page.

## Lessons

- [ ] **Day 31: Embeddings.** What an embedding is, similarity, choosing an embedding model.  
  *Build & commit:* Embed 10 sentences and print the most similar pairs.
- [ ] **Day 32: Chunking documents.** Chunk size, overlap, keeping section titles as metadata.  
  *Build & commit:* Chunk 50 drug labels into a JSONL file.
- [ ] **Day 33: Vector database: pgvector.** Install pgvector in Postgres (Docker or Neon), index, similarity query.  
  *Build & commit:* Load chunks and embeddings into Postgres.
- [ ] **Day 34: Retrieval + generation.** Top-k search, building the prompt with sources, citation format.  
  *Build & commit:* ask.py that answers with [source] citations.
- [ ] **Day 35: Refusing safely.** Thresholds, "I don't know" behaviour, no answer without a source.  
  *Build & commit:* Add a refusal when retrieval scores are low.
- [ ] **Day 36: Measuring retrieval.** Hit rate on 20 test questions; what to tune first.  
  *Build & commit:* retrieval-eval.md with before/after numbers.
- [ ] **Sunday review:** fill in `weekly-review.md`, update the progress table in the main README, post on LinkedIn.

## Project: Drug-label Q&A with citations

Load 50 public openFDA labels, split them into chunks, store embeddings in PostgreSQL with pgvector, and answer questions with the exact label section cited. Refuses when the answer is not in the documents.

**Done when:** Demo questions with cited answers, retrieval accuracy table, and README.

## Code

Put this week's code in this folder (for example `src/`, `tests/`, `requirements.txt`).
