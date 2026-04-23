# ARCHITECTURE.md — Spartano Brain

**Mapped:** 2026-04-15
**Focus:** System Design

---

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│  Next.js SPA (port 3000)                                    │
│  ├── Dashboard (15 pages)                                   │
│  ├── Hermes Chat                                            │
│  └── Vault Explorer                                        │
└─────────────────────────────────────────────────────────────┘
                          ↓ REST/SSE
┌─────────────────────────────────────────────────────────────┐
│  FastAPI Backend (port 8000)                                 │
│  ├── /ingest — PDF/Audio/URL processing                    │
│  ├── /rag — Semantic search                                │
│  └── /embeddings — Vector sync                             │
└─────────────────────────────────────────────────────────────┘
                          ↓
        ┌───────────────┼───────────────┐
        ↓               ↓               ↓
   Gemini          Pinecone         Obsidian
  (embedding)    (vectors)         (vault)
```

---

## Pattern

**Layered Architecture:**
1. **Router Layer** — FastAPI endpoints
2. **Service Layer** — Business logic
3. **Model Layer** — Pydantic schemas

**Frontend:** Next.js App Router (SPA mode)

---

## Entry Points

### Backend
- `backend/main.py` — FastAPI app factory
- `uvicorn main:app --reload --port 8000`

### Frontend
- `evy-dashboard/` — Next.js project
- `npm run dev` (port 3000)

---

## API Design

### Ingest Router (`/ingest`)
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/ingest/file` | Upload PDF/DOCX |
| POST | `/ingest/audio` | Upload audio |
| POST | `/ingest/text` | Raw text |
| POST | `/ingest/url` | URL content |
| GET | `/ingest/jobs/{id}` | Job status |
| SSE | `/ingest/stream/{id}` | Real-time progress |

### RAG Router (`/rag`)
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/rag/search` | Semantic search |
| GET | `/rag/search` | Search with params |

### Embeddings Router (`/embeddings`)
| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/embeddings/sync` | Sync vault to Pinecone |
| GET | `/embeddings/health` | Index health |
| GET | `/embeddings/gaps` | Knowledge gaps |

---

## Data Flow

### Ingestion Pipeline
```
Upload → Job Queue → Extract Text → Clean → Chunk → Embed → Store → Write Vault
         ↓                                          ↓
      Job Manager                              Pinecone
                                                 ↓
                                           Obsidian Vault
```

### RAG Pipeline
```
Query → Embed → Pinecone Search → Results → Return
```

---

## Key Abstractions

| Component | Responsibility |
|-----------|----------------|
| `job_manager.py` | Async job tracking, SSE progress |
| `extractor.py` | Text extraction from PDF/DOCX |
| `gemini.py` | Gemini API wrapper |
| `pinecone.py` | Pinecone client wrapper |

---

## External Dependencies

- **Whisper:** Audio transcription (via terminal/Claude Code, not FastAPI)
- **N8N:** Workflow orchestration (separate process)
- **EvolutionAPI:** WhatsApp messaging (separate process)
