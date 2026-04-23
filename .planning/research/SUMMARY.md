# Project Research Summary

**Project:** Spartana — Sistema de IA Operacional para PMEs
**Domain:** AI Agent Orchestration + Knowledge Management + WhatsApp Automation
**Researched:** 2026-04-17
**Confidence:** MEDIUM

## Executive Summary

Spartana v1.3 Intelligence adds an intelligence layer on top of the existing Hermes runtime and Paperclip control plane. The system uses a compiled knowledge approach (Karpathy LLM Wiki pattern) where raw sources are transformed into wiki pages, enabling semantic search via RAG without per-query raw retrieval. Experts build these systems with clear separation between control plane (registry, budget, skills manifest) and runtime (chat routing, task execution, skill orchestration).

The recommended approach for v1.3 is a phased IntelligenceService pattern: first stabilize the control plane connection, then implement Claude Code integration, then enhance knowledge compilation, and finally add multi-agent orchestration. Key pitfalls to avoid are agent loops without exit conditions, vault frontmatter contract violations, WhatsApp message loops, and cost cascades from unbounded context windows.

Critical research gaps remain: the Claude Code API integration path is not evident in the current codebase (HIGH severity), Paperclip backend location is unconfirmed (MEDIUM), and budget enforcement is not wired to actual LLM spend (MEDIUM).

---

## Key Findings

### Recommended Stack

The v1.3 Intelligence layer introduces NLP and graph processing libraries alongside the existing Hermes/Paperclip/FastAPI stack.

**Intelligence layer additions:**
- **spaCy** — Portuguese NER and entity extraction for note enrichment — enables automatic entity recognition during ingestion pipeline
- **sentence-transformers** — Semantic embedding generation for knowledge graph construction — complements Gemini embeddings with local model option
- **pandas** — Data analysis for vault metrics and agent performance tracking — processes structured data from knowledge operations
- **networkx** — Knowledge graph construction from extracted entities — enables relationship-aware queries beyond simple RAG

**Existing stack preserved:**
- Hermes Agent (port 8002) — Chat orchestration, skill routing, SSE execution logs
- Paperclip (port 8001) — Control plane, agent registry, budget tracking
- Claude Code (API) — Task execution engine
- FastAPI (port 8000) — Backend services
- Obsidian Vault — Knowledge base with Karpathy 3-layer structure
- Gemini embeddings + Pinecone — Vector search and RAG

### Expected Features

**Must have (table stakes) for v1.3 Intelligence:**
- Intent parsing — Hermes receives natural language, must route correctly
- Semantic search via RAG — Knowledge retrieval by meaning, not keywords
- Universal ingestion (PDF, text) — Enables knowledge capture
- Agent heartbeat — Confirms system is alive
- Job progress tracking — SSE visibility into long operations
- Context preservation — 50-message session history per PRD

**Should have (differentiators) for v1.3 Intelligence:**
- Vault Keeper agent — Self-organizing knowledge base with auto-classification
- Hermes plan-before-execute — System shows plan before acting, builds trust
- Execution streaming — SSE logs during skill execution for transparency
- Confidence scoring — `confianca` 0.0-1.0 per note for quality ranking
- Cross-agent context — Agents share knowledge via vault (SDR consults vault for scripts)

**Defer to v2+:**
- Video/audio ingestion pipeline — Complex, not MVP-critical
- Knowledge gap detection — Requires volume of queries first
- Spaced repetition learning queue — Manual digest is fine initially
- Hybrid search (BM25 + semantic) with cross-encoder reranking — High complexity
- Multi-agent orchestration hierarchy — Complex, requires stable foundation first

### Architecture Approach

Spartana uses a **two-plane architecture** with a knowledge compilation layer. Control plane (Paperclip) manages registry, budget, and skill manifests. Runtime (Hermes) handles chat routing, task execution, and vault integration. Claude Code serves as the execution engine within skills.

The **IntelligenceService pattern** for v1.3 adds:
1. NLP processing pipeline (spaCy) for entity extraction during ingestion
2. Knowledge graph construction (networkx) from extracted entities
3. Semantic analysis (sentence-transformers) for relationship discovery
4. Intelligence orchestration layer coordinating the above

**Major components:**
1. **Hermes Agent (port 8002)** — Routes intents to skills, streams execution logs, maintains session memory
2. **Paperclip (control plane)** — Agent registry, budget tracking, skill manifest, org chart
3. **IntelligenceService (new)** — Orchestrates NLP pipeline, knowledge graph, semantic analysis
4. **Claude Code** — Executes tasks within skills, produces artifacts
5. **Obsidian Vault** — Karpathy 3-layer knowledge (raw/wiki/outputs), index.md catalog

**Build order for Intelligence layer (4 phases):**
1. Stabilize control plane connection (Hermes to Paperclip)
2. Implement Claude Code integration (Hermes to Claude Code API)
3. Enhance knowledge compilation (outputs layer, contradiction detection, cross-references)
4. Multi-agent orchestration (Council/moderator pattern, hierarchical delegation)

### Critical Pitfalls

1. **Agent loops without exit conditions** — Hermes skills must define `max_iterations`, `completion_criteria`, and `exit_on_empty_context`. Without these, agents re-trigger same skill, causing budget explosion and vault pollution. Monitor `hermes/executions` for tasks exceeding 10 iterations.

2. **Vault frontmatter contract violation** — Notes without required YAML fields (`id`, `tipo`, `titulo`, `criado`, `status`, `tags`, `fonte`, `agente_criador`, `embedding_sync`, `confianca`) are invisible to RAG. Enforce at write time via VAULT_WRITE_HOOK. This is a Phase 1.3 launch blocker.

3. **WhatsApp message loops** — Bot sends message, customer replies, bot interprets reply as new intent, sends same response. Prevent with message deduplication (track last 10 message IDs per session), intent classification (new_intent | reply | system_notification), and 3-second cooldown between sends. Launch blocker.

4. **Cost cascade from unbounded context windows** — RAG returns top-10 results (potentially 10K tokens per query). Enforce hard limit: max 2048 tokens of RAG context per query. Daily token budget: R$ 10/day with alert at 70%, circuit breaker at 90%.

5. **Embedding drift / stale vector index** — Notes updated but embeddings not refreshed. RAG returns outdated information. Implement sync triggers: on note write, move, or delete. Weekly full re-sync scan for `embedding_sync: false` notes.

---

## Implications for Roadmap

Based on combined research, v1.3 Intelligence requires a 4-phase build order that respects architectural dependencies and avoids compounding debt from early pitfalls.

### Phase 1: Stabilize Control Plane Connection
**Rationale:** Runtime cannot execute without knowing which skills exist. Budget tracking must connect to actual LLM spend before intelligence layer is stress-tested.
**Delivers:** Hermes connected to Paperclip for skill manifest loading, budget tracking wired to LLM provider APIs, agent registry update flow documented.
**Addresses:** Vault frontmatter enforcement, session isolation per WhatsApp number.
**Avoids:** Pitfall 4 (cost cascade) — implement cost tracking alongside ingestion.

### Phase 2: Claude Code Integration + Basic Intelligence
**Rationale:** Execution engine is incomplete without Hermes invoking Claude Code API. Intelligence pipeline needs execution substrate.
**Delivers:** Hermes to Claude Code API invocation, skill loading and execution path, spaCy NER pipeline for entity extraction, sentence-transformers for semantic analysis.
**Addresses:** Intent parsing, semantic search via RAG, universal ingestion.
**Uses:** spaCy, sentence-transformers (new stack additions).

### Phase 3: Knowledge Compilation Enhancement
**Rationale:** Quality of intelligence responses depends on compiled wiki structure. Outputs layer enables generated artifacts.
**Delivers:** outputs/ layer implementation, contradiction detection in LINT operation, cross-reference automation, networkx knowledge graph from extracted entities.
**Addresses:** Vault Keeper auto-classification, confidence scoring, cross-agent context sharing.
**Implements:** IntelligenceService pattern coordinating NLP + graph + semantic analysis.

### Phase 4: Multi-Agent Orchestration
**Rationale:** Complex, requires stable foundation from Phases 1-3. Don't add until core loop validated.
**Delivers:** Council/moderator pattern from MEGA-BRAIN-SQUAD, hierarchical delegation (CEO to CTO/CMO/COO), budget pool management.
**Addresses:** Cross-agent coordination, squad-based organization.
**Avoids:** Pitfall 9 (over-engineered agent hierarchy).

### Phase Ordering Rationale

- **Dependencies drive order:** Control plane (Phase 1) before execution (Phase 2) before intelligence compilation (Phase 3) before multi-agent (Phase 4)
- **Pitfalls compound:** If Phase 1 shortcuts on frontmatter enforcement, every phase compounds the debt
- **Complexity budget:** Start with minimum viable orchestration (3 agents maximum in Phase 1-2), add only when existing agents show resource contention
- **WhatsApp launch blocker:** Message deduplication and intent classification must be implemented in Phase 2 before WhatsApp agent goes live

### Research Flags

Phases needing deeper research during planning:
- **Phase 2 (Claude Code Integration):** Integration path not evident in current codebase. Needs API design docs for Hermes to Claude Code invocation. HIGH severity.
- **Phase 3 (Knowledge Graph):** networkx knowledge graph implementation from extracted entities — novel pattern, sparse documentation. MEDIUM severity.
- **Phase 4 (Multi-Agent):** Council/moderator pattern from MEGA-BRAIN-SQUAD — needs validation that pattern translates to production. MEDIUM severity.

Phases with standard patterns (skip research-phase):
- **Phase 1 (Control Plane):** Manifest-based agent configuration is well-documented. FastAPI service-to-service communication is standard.
- **Phase 2 (RAG/Ingestion):** Chunked embeddings with confidence scoring is established pattern. spaCy NER for Portuguese is well-supported.

---

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| Stack | MEDIUM | Custom Hermes/Paperclip stack, general patterns verified. NLP libraries (spaCy, sentence-transformers) are standard. |
| Features | HIGH | Based on comprehensive PRD documentation. Differentiators need validation with real users. |
| Architecture | MEDIUM | Karpathy pattern verified via primary sources. Claude Code integration path not evident in codebase. |
| Pitfalls | MEDIUM | Based on documented patterns from similar systems (LangChain, AutoGPT, CrewAI). Web search unavailable during research. |

**Overall confidence:** MEDIUM

### Gaps to Address

- **Claude Code API integration:** Not evident in current codebase. Must design and implement Hermes to Claude Code invocation before Phase 2 begins.
- **Paperclip backend location:** Port 8001 not found in codebase. May be external service. Confirm before Phase 1 planning.
- **Budget enforcement mechanism:** Paperclip budget tracking not connected to actual LLM spend. Wire to API key quotas.
- **WhatsApp intent classification:** How to distinguish customer reply from new intent? Needs specific EvolutionAPI webhook design.
- **Portuguese NER accuracy:** spaCy Portuguese model performance on Spartana domain vocabulary (business/sales) needs validation.

---

## Sources

### Primary (HIGH confidence)
- Project code analysis (hermes_agent.py, paperclip-api.ts, main.py)
- Karpathy LLM Wiki pattern gist — core architecture
- claude-obsidian project (GitHub) — implements Karpathy pattern

### Secondary (MEDIUM confidence)
- PRD documentation (PRD-Cerebro-Spartano-v2.md) — feature requirements
- CrewAI documentation — multi-agent patterns
- LlamaIndex agentic RAG patterns — RAG enhancement guidance
- Understand-Anything (GitHub) — knowledge graph from wiki

### Tertiary (LOW confidence)
- Patterns inferred from LangChain GitHub issues, AutoGPT failure reports, CrewAI production deployments — need validation
- Brazilian LGPD audio retention requirements — consult legal specialist
- Gemini context window pricing tiers (2026 data) — verify current pricing

---

*Research completed: 2026-04-17*
*Ready for roadmap: yes*
