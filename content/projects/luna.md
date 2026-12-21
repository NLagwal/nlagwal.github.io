+++
title = "Luna"
description = "A campus information assistant using deterministic fact retrieval alongside hybrid RAG."
technologies = ["Python", "FastAPI", "PostgreSQL", "ChromaDB", "BM25", "Docker"]
repository = "https://github.com/NLagwal/Luna"
weight = 30
toc = true
+++

Luna is a conversational assistant built around information from my
university, Jaypee University of Information Technology (JUIT).

One problem with using RAG for this kind of application is that not
every question should be answered through semantic search.

If someone asks for a faculty member's contact information or an
official university fact, I'd much rather retrieve the exact record
than have an LLM piece together an answer from loosely related
documents.

That was the idea behind separating the retrieval architecture into
two different tracks.

## Retrieval architecture

### Track A: Deterministic retrieval

This handles information for which an exact answer should exist.

I used a structured fact registry for university information and a
PostgreSQL database for faculty and staff records.

The retrieval layer uses keyword matching and fuzzy name matching,
with ambiguity checks to avoid returning the wrong person's
information when names are similar.

### Track B: Semantic and lexical retrieval

For questions that need broader context, Luna uses a combination of:

- Dense vector retrieval through ChromaDB.
- BM25-based lexical ranking.
- Supplementary university documents and mirrored website content.

The two approaches are useful for different reasons. Vector search
helps with questions that don't use the exact terminology found in
the documents, while lexical retrieval can be useful when specific
terms or names matter.

Supplementary information is also accompanied by a disclaimer when
its reliability is lower than that of the structured sources.

## The backend

The backend is implemented using FastAPI.

Responses can be streamed through NDJSON, allowing the client to
display an answer as it is generated rather than waiting for the
entire response.

The frontend is a dependency-free JavaScript widget intended to be
embedded into an existing website. It maintains separate user
sessions and escapes generated content before rendering it.

PostgreSQL and ChromaDB are managed through Docker Compose.

## Evaluation

I put together a 50-question evaluation suite to test the retrieval
and question-answering pipeline.

The recorded run passed all 50 checks in that particular benchmark.

That doesn't mean the system answers every possible university
question correctly. The benchmark measures performance on a defined
set of questions, and its coverage is limited by the questions and
source material included.

The repository contains the evaluation results, architecture diagrams,
and implementation reports.

## What I took away from this

Not every problem involving an LLM needs to be solved by the LLM
itself.

Sometimes, a database lookup or a deterministic matching function
is simply a better tool for the job.

Luna was an exercise in combining these approaches within the
same application, rather than treating semantic retrieval as the
solution to everything.
