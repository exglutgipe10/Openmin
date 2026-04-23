# Technology Stack — Spartana AI Agent System

**Project:** Spartana — Sistema de IA Operacional para PMEs
**Researched:** 2026-04-17
**Confidence:** MEDIUM (project-specific custom stack, general patterns verified)

---

## Recommended Stack

### Core Architecture

| Layer | Technology | Version | Purpose | Confidence |
|-------|------------|---------|---------|------------|
| **Runtime (Agent)** | Hermes Agent | Custom | Chat orchestration, skill routing, SSE execution logs | MEDIUM |
| **Control Plane** | Paperclip | Custom | Agent management, budget tracking, skills manifest, issue system | MEDIUM |
| **Execution Engine** | Claude Code | API | Code execution, task completion, agentic workflows | HIGH |
| **Knowledge Base** | Obsidian Vault | Latest | Notes, docs, raw/wiki/outputs structure | HIGH |
| **LLM Backend** | Google Gemini | text-embedding-004 | Embeddings (768 dims, cosine metric) | HIGH |
| **Vector Store** | Pinecone | spartano-brain index | Semantic search, RAG context | HIGH |

### Backend Services

| Component | Technology | Port | Purpose | Confidence |
|-----------|------------|------|---------|------------|
| **FastAPI Main** | FastAPI + uvicorn | 8000 | Vault routes, RAG, embeddings, ingest | HIGH |
| **Hermes Agent** | FastAPI | 8002 | Chat, skill routing, vault integration | HIGH |
| **Paperclip** | External/Remote | 8001 | Agent/company/skills management | LOW |
| **EvolutionAPI** | WhatsApp API | 8080 | WhatsApp messaging channel | MEDIUM |
| **N8N** | Workflow | 5678 | Automation workflows | MEDIUM |

### Frontend

| Component | Technology | Purpose | Confidence |
|-----------|------------|---------|------------|
| **Framework** | Next.js 14 (App Router) | Dashboard, agent UI | HIGH |
| **State** | Zustand | Hermes/Paperclip state | HIGH |
| **Styling** | Tailwind CSS 3.4 | UI components | HIGH |
| **Icons** | lucide-react | Icon system | HIGH |
| **Animations** | framer-motion | Transitions | MEDIUM |
| **Charts** | recharts | Analytics | MEDIUM |

---

## Existing Implementation Analysis

### Hermes Agent (Port 8002) — Runtime Layer

**What it does:**
- Routes user messages to skills (knowledge.ingest, knowledge.query, content.create, sdr.prospect, etc.)
- Executes skills by calling backend APIs (RAG search, vault stats, embedding sync)
- Maintains session history per user
- Streams execution logs via SSE

**Patterns used:**
- Simple keyword-based routing (not ML-based)
- Skill → Squad mapping for organization
- Integration with vault backend (port 8000) for actual work

**Table stakes:** Session management, skill routing, SSE streaming
**Differentiating:** Squad-based organization, tight vault integration

---

### Paperclip — Control Plane Layer

**What it does:**
- Agent CRUD (create, read, update, delete agents)
- Company management with budget tracking
- Skills manifest system
- Issue/ticket management
- Agent heartbeat monitoring

**Patterns used:**
- Manifest-based agent configuration
- Budget/cost tracking per company
- Permission system (canCreateAgents, canApproveIssues, canManageBudget)
- Heartbeat tasks for agent health

**Table stakes:** Agent lifecycle management, permissions
**Differentiating:** Budget control integration, heartbeat task system

---

### Knowledge Base — Obsidian + RAG

**What it does:**
- Raw → Wiki → Outputs structure (Karpathy method)
- Frontmatter with required fields: id, tipo, titulo, criado, status, tags, fonte, embedding_sync
- Vector embeddings for semantic search
- Orphan note detection (Vault Keeper)

**Patterns used:**
- Chunked text for embedding (via chunk_text)
- Namespace-based vector organization
- Confidence scoring on RAG results (high >0.8, medium >0.6, low otherwise)

**Table stakes:** Vector embeddings, semantic search, note organization
**Differentiating:** Vault Keeper orphan detection, Karpathy 3-layer method

---

## 2025-2026 AI Agent Stack Landscape

### Agent Frameworks (Market Comparison)

| Framework | Type | Best For | Spartana Alignment |
|-----------|------|----------|-------------------|
| **LangChain/LangGraph** | General | Complex chains, production RAG | Not using (custom Hermes) |
| **CrewAI** | Multi-agent | Team collaboration, sequential/hierarchical tasks | Not using |
| **Letta** | Memory-first | Persistent agents,MemGPT-style memory | Not using |
| **AutoGen** | Multi-agent | Microsoft ecosystem, code-heavy | Not using |
| **Custom (Spartana)** | Domain-specific | Tight WhatsApp/vault integration | **Primary stack** |

**Rationale:** Spartana uses a custom stack rather than mainstream frameworks because:
1. Hermes provides tight integration with the vault knowledge system
2. WhatsApp-first design (EvolutionAPI) isn't native to any framework
3. Squad-based agent organization is domain-specific

---

### Control Plane Patterns

**Standard approaches:**
1. **Manifest-based** — Agents defined in config (used by Paperclip)
2. **YAML/JSON declarative** — e.g., CrewAI YAML definitions
3. **Database-backed** — Agent state in SQL/NoSQL

**Spartana approach:** Manifest + API hybrid (Paperclip has both `/manifest` endpoint and CRUD API)

---

### RAG/Knowledge Patterns

**Current state-of-the-art:**
- Agentic RAG: LLMs decide when to retrieve vs process
- Hybrid search: Vector + BM25 keyword
- Re-ranking: Cross-encoders for precision
- Self-RAG: Adaptive retrieval based on confidence

**Spartana approach:** Simple RAG with chunked embeddings, confidence scoring. Room for improvement with agentic RAG patterns.

---

## What Is Table Stakes (2025-2026)

Required for any production agent system:

| Feature | Why | Spartana Status |
|---------|-----|----------------|
| **LLM API access** | Core capability | Gemini API |
| **Tool/function calling** | Agent actions | Via Claude Code |
| **Memory/session** | Context continuity | Hermes sessions |
| **Vector embeddings** | Knowledge retrieval | Gemini embeddings + Pinecone |
| **SSE/streaming** | Real-time UX | Hermes SSE |
| **Error handling** | Reliability | Basic HTTPException |
| **Rate limiting** | Cost control | Paperclip budget |

---

## What Is Differentiating (2025-2026)

Features that set systems apart:

| Feature | Value | Spartana Status |
|---------|-------|----------------|
| **Squad-based organization** | Teams of agents with roles | Implemented |
| **Vault Keeper** | Automatic knowledge gap detection | Implemented |
| **WhatsApp-first** | Direct customer channel | EvolutionAPI |
| **Karpathy knowledge method** | Structured learning | Raw/wiki/outputs |
| **Heartbeat tasks** | Agent health monitoring | Paperclip |

---

## Gaps and Recommendations

### Immediate (MVP)

| Gap | Recommendation | Complexity |
|-----|----------------|------------|
| Claude Code integration | Not evident in current code — needs explicit integration with Hermes | MEDIUM |
| Paperclip backend | Port 8001 not found in codebase — may be external service | UNKNOWN |
| Error recovery | No retry logic in Hermes skill execution | LOW |

### Future (Post-MVP)

| Gap | Recommendation | Complexity |
|-----|----------------|------------|
| Agentic RAG | Upgrade from simple retrieval to agentic (Letta/CrewAI patterns) | MEDIUM |
| Multi-agent orchestration | CrewAI-style hierarchical or sequential execution | HIGH |
| Observability | Add tracing, metrics, alert hooks | MEDIUM |
| Budget enforcement | Paperclip budget tracking not connected to actual LLM spend | MEDIUM |

---

## Sources

| Source | Type | Confidence |
|--------|------|------------|
| Project code analysis (hermes_agent.py, paperclip-api.ts, main.py) | Primary | HIGH |
| CrewAI documentation | WebFetch | MEDIUM |
| LlamaIndex agentic RAG patterns | WebFetch | MEDIUM |
| Anthropic Claude Code API | Training data | MEDIUM |

---

## Appendix: File Locations

| File | Purpose |
|------|---------|
| `e:\AI\Spartano\Will-Transcribe\backend\hermes_agent.py` | Hermes runtime (port 8002) |
| `e:\AI\Spartano\Will-Transcribe\backend\main.py` | Vault/RAG backend (port 8000) |
| `e:\AI\Spartano\evy-dashboard\src\lib\hermes-api.ts` | Hermes frontend client |
| `e:\AI\Spartano\evy-dashboard\src\lib\paperclip-api.ts` | Paperclip frontend client |
| `e:\AI\Spartano\evy-dashboard\src\stores\hermes-store.ts` | Hermes Zustand store |
