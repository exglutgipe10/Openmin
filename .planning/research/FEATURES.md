# Feature Landscape

**Domain:** AI Agent System for Operational Intelligence (Spartana)
**Researched:** 2026-04-17
**Confidence:** HIGH (based on comprehensive PRD documentation)

---

## Table Stakes

Features users/clients expect. Missing any of these = product feels incomplete or untrustworthy.

### Agent Orchestration

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| Intent parsing | Users speak naturally, system must understand | Medium | Hermes receives NL intent, must route correctly |
| Skill routing | Connect user intent to right action | Medium | 12+ skills defined in PRD |
| Agent heartbeat | Verify agents are alive/responsive | Low | Basic health check per agent |
| Task queue | Background execution without blocking | Medium | Jobs processed async, results streamed |
| Context preservation | Conversation memory across turns | Medium | 50-message session history per PRD |

### Knowledge Management (Karpathy Method)

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| Universal ingestion | Any content type into system | High | PDF, audio, video, URL, text all supported |
| Atomic notes | One idea per note for retrieval | Medium | Karpathy principle, YAML frontmatter required |
| Backlink creation | Connections between related concepts | Medium | Manual + automatic linking |
| Vault organization | Self-organizing structure | Medium | Vault Keeper agent auto-classifies |
| Semantic search | Find knowledge by meaning, not keywords | Medium | RAG with Pinecone + Gemini embeddings |

### WhatsApp Automation

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| Message send/receive | Core channel functionality | Low | EvolutionAPI instance `secretaria-v3` ready |
| Media handling | Receive and send images/documents | Medium | WhatsApp supports images, PDFs, audio |
| Typing indicators | Show agent is processing | Low | UX expectation for perceived responsiveness |
| Read receipts | Know when messages were read | Low | Track engagement |
| Webhook integration | Receive incoming messages | Low | EvolutionAPI provides webhooks |

### Operational Reporting

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| Activity stream | Real-time pulse of system | Low | SSE-based feed of all events |
| Agent status dashboard | Who is online, who is working | Low | Status dots: online/working/offline |
| Vault growth metrics | Is knowledgebase expanding | Low | Notes created per day, by type |
| Embedding health | Is vector search working | Medium | Index health, coverage percentage |
| Job progress tracking | Long operations need visibility | Low | SSE streams for ingestion jobs |

---

## Differentiators

Features that set Spartana apart. Not expected by users, but highly valued when present.

### Knowledge-First Architecture

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| Vault Keeper agent | Self-organizing knowledge base | High | Auto-classifies, links, detects duplicates |
| Knowledge gap detection | System tells you what it doesn't know | High | Queries without results = content gap |
| Embedding namespaces | Fine-grained search by content type | Medium | books, meetings, concepts, clients separated |
| Hybrid search (BM25 + semantic) | Best of keyword and semantic | High | Reranking with cross-encoder |
| Learning queue | Spaced repetition for knowledge digest | High | Anki-like review for manual knowledge capture |

### Operational Intelligence

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| Hermes plan-before-execute | System shows plan before acting | Medium | Builds trust, allows correction |
| Execution streaming | Watch agent think in real-time | Medium | SSE logs during skill execution |
| Cross-agent context | Agents share knowledge via vault | Medium | SDR consults vault for scripts |
| Feedback loop | Successful executions feed back to knowledge | High | Results become new notes automatically |
| Confidence scoring | System rates its own knowledge quality | Medium | `confianca` 0.0-1.0 per note |

### WhatsApp Intelligence

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| Contextual responses | Agent uses vault knowledge in replies | High | RAG + LLM generates contextual answers |
| Conversation memory | Remembers past interactions | Medium | Stored in vault by customer |
| Automated follow-up sequences | N8N workflows for 3/7/14 day follow-up | Medium | Already designed in workflows |
| Lead scoring | Qualify prospects automatically | Medium | BANT-style qualification |

---

## Anti-Features

Features to explicitly NOT build.

| Anti-Feature | Why Avoid | What to Do Instead |
|--------------|-----------|-------------------|
| Mobile app | Adds maintenance burden, Obsidian is sufficient | Focus on web dashboard UX |
| ERP/PDV integrations | Scope creep, premature B2B | WhatsApp + Google Sheets only for MVP |
| Multi-channel support beyond WhatsApp | Fragmentation of attention | Master WhatsApp first |
| SaaS/productization before internal validation | Risk of building for wrong audience | Validate internally first |
| Custom LLMs or fine-tuning | Cost and complexity | Gemini API + embeddings is sufficient |
| Dashboard before stable backend | Frontend depends on working backend | Backend MVP first |

---

## Feature Dependencies

```
[Universal Ingestion] → [Vault Keeper] → [Embeddings Sync]
        ↓                   ↓                ↓
[RAG Search] ←── [Pinecone Index] ←── [Gemini Embeddings]
        ↓
[Hermes Intent] → [Skill Routing] → [Agent Execution]
        ↓                                    ↓
[WhatsApp Response] ←── [Context from RAG] ←┘
```

**Critical Path for MVP:**
1. Universal Ingestion must work before RAG can function
2. RAG must work before Hermes can provide contextual responses
3. WhatsApp integration depends on Hermes for intelligent responses

---

## MVP Recommendation

### Phase 1 Priorities (Foundation)

**Must Have (Table Stakes):**
1. Universal ingestion (PDF, text) - enables knowledge capture
2. Semantic search via RAG - enables knowledge retrieval
3. WhatsApp message send/receive - core channel
4. Basic agent heartbeat - confirms system alive
5. Job progress tracking - visibility into long operations

**Should Have (Light Differentiators):**
1. Vault organization with Vault Keeper
2. Typing indicators and read receipts
3. Activity stream dashboard

**Must Defer:**
1. Video/audio ingestion pipeline (complex, not MVP-critical)
2. Knowledge gap detection (requires volume of queries first)
3. Spaced repetition learning queue (manual digest is fine initially)

### Phase 2 Priorities (Intelligence)

1. Hermes plan-before-execute
2. Contextual WhatsApp responses (RAG + LLM)
3. Confidence scoring on notes
4. Automated follow-up sequences

### Phase 3+ Priorities (Scale)

1. Video/audio ingestion
2. Cross-agent context sharing
3. Knowledge gap detection
4. Feedback loop automation

---

## Sources

- **PRD:** `e:\AI\Spartano\Spec\PRD-Cerebro-Spartano-v2.md` (primary source)
- **Architecture:** `e:\AI\Spartano\.planning\codebase\ARCHITECTURE.md`
- **Stack:** `e:\AI\Spartano\.planning\codebase\STACK.md`
- **Roadmap:** `e:\AI\Spartano\.planning\ROADMAP.md`

---

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| Agent Orchestration | HIGH | 12 skills defined, Hermes routing specified in PRD |
| Knowledge Management | HIGH | Karpathy method detailed, Vault structure defined |
| WhatsApp Automation | HIGH | EvolutionAPI integrated, N8N workflows exist |
| Operational Reporting | MEDIUM | Dashboard pages defined but implementation pending |
| Differentiators | MEDIUM | Features exist in PRD but may need validation |

---

## Open Questions

1. **Vox or Alpha?**: No mention of voice interaction in PRD - clarify if WhatsApp voice notes are in scope
2. **Human handoff**: What triggers escalation from bot to human? Not defined in PRD
3. **Multi-tenant**: Is this single business or multi-tenant B2B? PRD says internal-first, but architecture supports multi-tenant
4. **Feedback mechanism**: How does user rate agent response quality? Not specified
5. **Retention policy**: How long to keep conversation history? Not defined
