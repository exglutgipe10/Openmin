# Architecture — Spartana AI Agent System

**Project:** Spartana — Sistema de IA Operacional para PMEs
**Document:** Architecture Dimension
**Researched:** 2026-04-17
**Confidence:** MEDIUM

---

## Executive Summary

Spartana uses a **two-plane AI agent architecture** with knowledge compilation via the Karpathy LLM Wiki pattern. The system separates **control plane** (orchestration, budget, audit) from **runtime** (execution), with a persistent compiled knowledge base bridging interactions.

**Core components:**
- **Control Plane:** Paperclip (agent registry, budget tracking, skill manifest)
- **Runtime:** Hermes Agent (FastAPI, chat routing, task execution)
- **Execution Engine:** Claude Code (task-level execution via skills)
- **Knowledge Base:** Obsidian vault with Karpathy 3-layer pattern (raw/wiki/outputs)

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        EXTERNAL LAYER                           │
│  WhatsApp (EvolutionAPI)  │  N8N  │  Frontend (Next.js)         │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                      AGENT SYSTEM                               │
│                                                                 │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐        │
│  │  Paperclip  │────▶│   Hermes   │────▶│ Claude Code │        │
│  │(Control Plane)    │  (Runtime)  │     │(Execution)  │        │
│  └─────────────┘     └─────────────┘     └─────────────┘        │
│        │                   │                   │                 │
│        │           ┌───────┴───────┐           │                 │
│        │           ▼               ▼           │                 │
│        │    ┌──────────┐    ┌──────────┐        │                 │
│        │    │ Evy     │    │ Squads   │        │                 │
│        │    │ (CEO)   │    │ (Agents) │        │                 │
│        │    └──────────┘    └──────────┘        │                 │
│        │           │               │             │                 │
│        └───────────┼───────────────┘             │                 │
│                    ▼                             │                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │                  KNOWLEDGE BASE                            │ │
│  │  ┌─────────┐    ┌─────────┐    ┌─────────────────────────┐ │ │
│  │  │  raw/   │───▶│  wiki/  │───▶│  outputs/ (future)      │ │ │
│  │  │(sources)│    │(compiled│    │  (generated artifacts)  │ │ │
│  │  └─────────┘    │ knowledge)   └─────────────────────────┘ │ │
│  │                 └─────────┘                                │ │
│  │                       │                                     │ │
│  │                       ▼                                     │ │
│  │              ┌─────────────────┐                           │ │
│  │              │  index.md       │                           │ │
│  │              │  (catalog)      │                           │ │
│  │              └─────────────────┘                           │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

---

## Component Boundaries

### Control Plane — Paperclip

| Responsibility | Boundaries | Communicates With |
|----------------|------------|-------------------|
| Agent registry | Evy, CTO, CMO, COO registered here | Hermes (runtime requests) |
| Budget tracking | R$ 300/month budget limit | LLM providers (actual spend) |
| Skill manifest | SKILLS/ folder index | Claude Code (skill loading) |
| Org chart | Paperclip-Org-Spartana.md | Squads (delegation) |

**Key files:**
- `wiki/MAPS/Paperclip-Org-Spartana.md` — Org chart, agent registry
- `SKILLS/INDEX.md` — Available skills catalog

### Runtime — Hermes Agent

| Responsibility | Boundaries | Communicates With |
|----------------|------------|-------------------|
| Chat handling | WhatsApp messages via EvolutionAPI | EvolutionAPI, Paperclip |
| Task routing | Routes to skills/squads based on intent | Claude Code, Vault |
| Session memory | Cross-session protocol via feedback files | Obsidian vault |
| Skill orchestration | Loads and executes skills | Claude Code (via skills) |

**Port:** 8002 (FastAPI)
**Entry:** `backend/main.py` or Hermes-specific entry

### Execution Engine — Claude Code

| Responsibility | Boundaries | Communicates With |
|----------------|------------|-------------------|
| Task execution | Runs within skills, code, workflows | Hermes (calls) |
| Code generation | Produces artifacts, updates vault | Obsidian vault |
| Skill invocation | Loads SKILLS/*.md instructions | SKILLS/ folder |

**Integration path:** Hermes invokes Claude Code via API (not evident in current codebase)

### Knowledge Base — Obsidian Vault

| Layer | Path | Purpose | Written By |
|-------|------|---------|------------|
| Raw Sources | `raw/sources/` | Immutable source documents | Human (drop files) |
| Wiki (compiled) | `wiki/` | LLM-generated summaries, entities | Hermes/Claude Code |
| Outputs (future) | `outputs/` | Generated artifacts, reports | Agents |

**Key files:**
- `SCHEMA.md` — Structure conventions
- `CLAUDE.md` — LLM instructions (INGEST, QUERY, LINT operations)
- `index.md` — Master catalog
- `log.md` — Action registry

---

## Data Flow

### Knowledge Compilation Flow (Karpathy Pattern)

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ New Source  │────▶│  INGEST     │────▶│  LLM reads  │────▶│ Wiki pages  │
│ (raw/sources)     │  operation  │     │  & extracts │     │  created    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
                                                                    │
                                                                    ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Cross-ref   │◀────│ LLM updates │◀────│ Contradic. │◀────│ Entity pages│
│ links added │     │ index.md    │     │ flagged     │     │ updated     │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
```

### Agent Query Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ User Query  │────▶│  Hermes     │────▶│ QUERY op    │────▶│ LLM reads   │
│ (WhatsApp)  │     │  receives   │     │ triggered   │     │ index.md    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
                                                                    │
                                                                    ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Synthesized │◀────│ Hermes      │◀────│ wiki pages  │◀────│ Follow      │
│ response    │     │ formats     │     │ consulted   │     │ [[links]]   │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
```

### Task Execution Flow (with Claude Code)

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Task        │────▶│ Hermes      │────▶│ Paperclip   │────▶│ Claude Code │
│ request     │     │ routes      │     │ (skill load)│     │ executes    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
                                                                    │
                                                                    ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│ Task        │◀────│ Hermes      │◀────│ Vault       │◀────│ Artifacts   │
│ result      │     │ returns     │     │ updated     │     │ produced    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
```

---

## Patterns to Follow

### Pattern 1: Control Plane / Runtime Separation

**What:** Paperclip handles orchestration (registry, budget, skills) while Hermes handles execution (chat, routing, skills).

**When:** All agent interactions. Hermes never directly modifies agent registry or budget.

**Example:**
```
# Paperclip (control plane) — tracks what agents exist
Paperclip-Org-Spartana.md:
  - Agent registry
  - Budget limits
  - Skill manifest

# Hermes (runtime) — routes and executes
Hermes:
  - Receives WhatsApp message
  - Identifies intent
  - Loads required skill from SKILLS/
  - Delegates to Claude Code for execution
```

### Pattern 2: Karpathy LLM Wiki 3-Layer Compilation

**What:** Sources are compiled into a persistent wiki, not retrieved per-query.

**When:** Knowledge-intensive operations (ingestion, queries, synthesis).

**Example:**
```
raw/sources/     → Immutable sources (PDFs, videos, articles)
     ↓ INGEST
wiki/            → LLM-written summaries, entity pages, cross-references
     ↓ QUERY
Response         → Synthesized from compiled wiki, not raw retrieval
```

### Pattern 3: Skill-Based Execution

**What:** Tasks execute through skills defined in SKILLS/ folder.

**When:** Any task requiring Claude Code execution.

**Example:**
```
SKILLS/spartano-llm-wiki/
  SKILL.md           → Main skill definition
  references/        → Supporting docs
  scripts/           → Optional automation

Hermes loads SKILL.md → Claude Code follows instructions → Result
```

### Pattern 4: Cross-Session Memory via Vault

**What:** Session continuity achieved through feedback files in vault root.

**When:** Multi-session operations.

**Example:**
```
feedback_meta-learning.md       → Hermes cross-session memory
Claude_feedback_meta-learning.md → AIOX cross-session memory
log.md                         → Append-only action registry
```

---

## Anti-Patterns to Avoid

### Anti-Pattern 1: Direct raw/ Editing

**What:** Editing files in `raw/sources/` directly.
**Why bad:** Breaks the immutability principle. Raw sources are the source of truth.
**Instead:** Mark as ingested, create wiki pages, let LLM maintain compiled layer.

### Anti-Pattern 2: Query Against Raw Sources

**What:** RAG-style retrieval from raw documents at query time.
**Why bad:** No accumulation, rediscover every time, no cross-references.
**Instead:** Query the compiled wiki where relationships already exist.

### Anti-Pattern 3: Bypassing Paperclip for Agent Registry

**What:** Adding agents directly without updating Paperclip registry.
**Why bad:** Budget tracking and org structure become inconsistent.
**Instead:** Always update Paperclip-Org-Spartana.md for new agents.

### Anti-Pattern 4: Single-Pass Ingestion

**What:** Processing multiple raw files in one operation.
**Why bad:** Context overflow, inconsistent wiki integration.
**Instead:** INGEST operation processes ONE file at a time.

---

## Scalability Considerations

| Concern | At 1 Agent | At 5 Agents | At 20+ Agents |
|---------|------------|-------------|---------------|
| **Control Plane** | Paperclip simple registry | Need budget per-agent | Need hierarchical org |
| **Knowledge** | Single vault | Squad-specific vaults | Federated vaults |
| **Routing** | Hermes direct | Intent classification | Multi-agent orchestration |
| **Budget** | R$ 300/month total | Per-agent budgets | Budget pools |

---

## Build Order Implications

### Phase 1: Stabilize Control Plane Connection

**Why first:** Runtime cannot execute without knowing which skills exist.
- Connect Hermes to Paperclip for skill manifest loading
- Verify budget tracking connects to actual LLM spend
- Document agent registry update flow

### Phase 2: Implement Claude Code Integration

**Why second:** Execution engine is incomplete without this.
- Hermes → Claude Code API invocation
- Skill loading and execution path
- Result formatting back to Hermes

### Phase 3: Enhance Knowledge Compilation

**Why third:** Quality of responses depends on compiled wiki.
- Implement outputs/ layer for generated artifacts
- Add contradiction detection in LINT operation
- Cross-reference automation

### Phase 4: Multi-Agent Orchestration

**Why last:** Complex, requires stable foundation.
- Council/moderator pattern from MEGA-BRAIN-SQUAD
- Hierarchical delegation (CEO → CTO/CMO/COO)
- Budget pool management

---

## Research Gaps

| Gap | Severity | Mitigation |
|-----|----------|------------|
| Claude Code API integration path | HIGH | Design docs for Hermes → Claude Code invocation |
| Paperclip backend location | MEDIUM | Confirm if external service or needs building |
| Budget enforcement mechanism | MEDIUM | Wire Paperclip to LLM provider APIs |
| Outputs layer implementation | LOW | Future phase, pattern understood |

---

## Source

- [Karpathy LLM Wiki pattern gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — HIGH confidence
- [claude-obsidian project](https://github.com/AgriciDaniel/claude-obsidian) — HIGH confidence (implements Karpathy pattern)
- [Understand-Anything](https://github.com/Lum1104/Understand-Anything) — MEDIUM confidence (knowledge graph from wiki)
- Project files (SCHEMA.md, CLAUDE.md, Paperclip-Org-Spartana.md) — HIGH confidence (verified source)

---

**Quality Gate:**
- [x] Components clearly defined with boundaries
- [x] Data flow direction explicit
- [x] Build order implications noted
