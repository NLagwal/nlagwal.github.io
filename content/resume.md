+++
title = "Résumé"
type = "resume"
pdf = "/resume.pdf"
description = "Education, professional experience, projects and technical skills."
+++

I'm a computer science undergraduate working mostly in TypeScript, Python
and Linux. I build web apps, LLM tooling and local inference setups.

[Email](mailto:nakullagwal@gmail.com) ·
[LinkedIn](https://linkedin.com/in/nakullagwal) ·
[GitHub](https://github.com/NLagwal)

## Experience

### CLUMZY Innovations — Padh.ai

**AI Engineer** · July 2026 – October 2026

- Built the AI layer for a multi-tenant educational platform: a three-tier generation pipeline with local quantized models, hosted JSON-schema fallbacks and semantic reranking.
- Implemented section-scoped retrieval grounding with fail-closed responses and sanitized citations; shipped Socratic tutoring, viva simulation and quiz generation.

### Enicilion Experience Private Limited

**Software Engineering Intern (Full-Stack & Systems)** · January 2026 – July 2026

- Built Razorpay webhook processing with idempotency keys: Redis `SET NX` locks, HMAC verification and a persistent idempotency table so retries cannot charge someone twice.
- Worked across the TypeScript React/Vite frontend and Express/Prisma backend; deployed on AWS EC2 with a Sharp WebP media pipeline, JWT auth, Redis caching and rate limiting.

## Education

### Jaypee University of Information Technology

B.Tech in Computer Science and Engineering

2024 – 2028 · Solan, Himachal Pradesh, India

## Selected projects

### [Orion](/projects/orion/)

Adaptive endurance coaching using a fine-tuned language model and a gradient-boosted action router.

- Built a 2,230-example dataset from PMData wearable telemetry and fine-tuned Qwen 2.5 3B with QLoRA.
- On 235 held-out examples: 100% valid JSON, 99.1% schema-valid and 88.5% action accuracy with the router, against 68.5% for the LLM alone.
- Exported 8-bit Q8 GGUF and ran local inference through `llama-server`.

### [RedLine](https://github.com/NLagwal/RedLine)

Voice red-teaming NPC for opt-in phone drills, built for the Twilio Voice AI Hackathon Track 2.

- Plays a social-engineering attacker, fires a mid-call trap and breaks character to coach the caller.
- Twilio Agent Connect, Gemini 2.5 Flash; inbound IVR menu and outbound calls from a web dashboard.

### [Luna](/projects/luna/)

Campus RAG assistant combining deterministic fact retrieval with vector and keyword search.

- Deterministic fact registry with fuzzy matching, plus ChromaDB dense search and BM25 ranking over campus documents.
- FastAPI backend with fail-closed responses and a chat widget with input sanitization and streaming.

[All projects →](/projects/)

## Open source

Merged PRs in llama.cpp (#33319, #33370, #33433 — Jinja template engine fixes with regression tests), uproot, btop, dux-shell and pi.nvim.

[View contributions →](/contributions/)

## Technical skills

**Languages:** TypeScript, JavaScript, Python, C/C++, Rust, SQL (PostgreSQL), Bash.

**Web and desktop:** Node.js, React, Express, Prisma, Tailwind CSS, Tauri.

**AI and agents:** Claude Code, Codex, MCP, LLM agents, tool calling, voice agents, Twilio Voice, RAG, llama.cpp, GGUF, Ollama / LM Studio, Unsloth, QLoRA.

**Systems and infrastructure:** Linux (Gentoo daily driver, custom kernel), Docker, AWS EC2, Redis, PM2, Git, eBPF.
