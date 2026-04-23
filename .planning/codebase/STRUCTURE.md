# STRUCTURE.md — Spartano Brain

**Mapped:** 2026-04-15
**Focus:** Directory Layout

---

## Root Structure

```
E:\AI\Spartano\
├── .planning/           # GSD planning artifacts
├── agents/              # Agent definitions
├── backend/            # FastAPI backend
├── evy-dashboard/     # Next.js frontend
├── spartano-vault/    # Obsidian vault (knowledge base)
├── .mcp.json         # MCP config
└── PLAN.md           # Original plan
```

---

## Backend Structure

```
backend/
├── main.py              # FastAPI app entry
├── config.py            # Pydantic settings
├── requirements.txt    # Python deps
├── models/
│   ├── ingest.py       # Ingestion Pydantic models
│   └── rag.py          # RAG Pydantic models
├── routers/
│   ├── ingest.py       # /ingest endpoints
│   ├── rag.py          # /rag endpoints
│   └── embeddings.py   # /embeddings endpoints
└── services/
    ├── extractor.py   # Text extraction
    ├── gemini.py       # Gemini API
    ├── pinecone.py     # Pinecone client
    └── job_manager.py  # Job tracking
```

---

## Frontend Structure

```
evy-dashboard/
├── src/
│   ├── app/            # Next.js App Router pages
│   │   ├── page.tsx   # Dashboard home
│   │   ├── ingestao/  # Ingestion UI
│   │   ├── vault/     # Vault explorer
│   │   ├── hermes/    # Hermes chat
│   │   ├── rag/       # RAG search
│   │   ├── pipeline/  # CRM pipeline
│   │   ├── sdr/       # SDR page
│   │   ├── agents/    # Agent status
│   │   └── ...
│   └── components/
│       └── DashboardLayout.tsx
├── package.json
├── next.config.js
├── tailwind.config.js
└── tsconfig.json
```

---

## Vault Structure

```
spartano-vault/
├── 00-INBOX/           # New content (auto-processed)
├── 01-MAPS/           # MOCs (Map of Content)
├── 02-PERMANENT/      # Permanent notes
├── 03-PROJECTS/       # Project notes
├── 04-CLIENTS/        # Client notes
├── 05-LEARNING/       # Learning notes
├── 06-TEMPLATES/      # Note templates
├── 07-ARCHIVE/        # Archived notes
└── 09-META/           # Metadata/stats
```

---

## Key Files

| File | Purpose |
|------|---------|
| `backend/main.py` | FastAPI entry point |
| `backend/config.py` | Environment settings |
| `evy-dashboard/src/app/page.tsx` | Dashboard home |
| `evy-dashboard/src/components/Sidebar.tsx` | Navigation sidebar |
| `PLAN.md` | Original project plan |

---

## Naming Conventions

| Type | Convention |
|------|------------|
| Python files | `snake_case.py` |
| API routers | `snake_case.py` (plural: ingest, rag, embeddings) |
| Frontend pages | `page.tsx` |
| Vault notes | `kebab-case.md` |
| MOC notes | `MOC-{Topic}.md` |
