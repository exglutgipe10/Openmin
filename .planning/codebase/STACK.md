# STACK.md — Spartano Brain

**Mapped:** 2026-04-15
**Focus:** Technology Stack & Dependencies

---

## Languages & Runtime

| Layer | Technology |
|-------|------------|
| **Backend** | Python 3.11+ |
| **Frontend** | TypeScript, Node.js 20+ |
| **AI/Embeddings** | Google Gemini (gemini-embedding-2-preview) |
| **Vector Store** | Pinecone (768 dimensions, cosine metric) |
| **File System** | Obsidian Vault (local path via WSL `/mnt/e/`) |

---

## Backend Stack

| Component | Technology |
|-----------|------------|
| **Framework** | FastAPI |
| **Settings** | pydantic-settings (BaseSettings) |
| **Server** | uvicorn (reload=True, port 8000) |
| **PDF Processing** | pypdf2, pdfplumber |
| **DOCX Processing** | python-docx |
| **Audio Processing** | ffmpeg |
| **Transcription** | Whisper (local, via terminal/Claude Code) |

### Requirements (backend)
```
fastapi
uvicorn
pydantic-settings
python-multipart
pypdf2
pdfplumber
python-docx
httpx
```

---

## Frontend Stack

| Component | Technology |
|-----------|------------|
| **Framework** | Next.js 14 (App Router, SPA mode) |
| **UI** | React 18, Tailwind CSS 3.4 |
| **Icons** | lucide-react |
| **Animations** | framer-motion |
| **State** | Zustand |
| **Charts** | recharts |
| **Graph** | d3 |
| **Data Fetching** | SWR |
| **Styling** | tailwind-merge, clsx |

### Dependencies (frontend)
```
next: ^14.2.0
react: ^18.3.0
tailwindcss: ^3.4.0
zustand: ^4.5.0
recharts: ^2.12.0
d3: ^7.9.0
framer-motion: ^11.0.0
lucide-react: ^0.400.0
swr: ^2.2.0
```

---

## External Integrations

| Service | Purpose | Key |
|---------|---------|-----|
| **Google Gemini** | Embeddings (text-embedding-004) | `GEMINI_API_KEY` |
| **Pinecone** | Vector store (index: spartano-brain) | `PINECONE_API_KEY` |
| **Obsidian Vault** | Knowledge base (local FS) | `VAULT_PATH` |
| **EvolutionAPI** | WhatsApp messaging (separate service) | `API_KEY` |
| **N8N** | Workflow automation (separate service) | webhook: 5678 |

---

## Configuration

Configuration via `.env` file:

```env
GEMINI_API_KEY=
PINECONE_API_KEY=
PINECONE_INDEX_NAME=spartano-brain
PINECONE_ENDPOINT=https://will-transcribe-h6t25iu.svc.aped-4627-b74a-pinecone.io
VAULT_PATH=/mnt/e/AI/Spartano/spartano-vault
EMBEDDING_MODEL=gemini-embedding-2-preview
EMBEDDING_DIMENSIONS=768
CHUNK_SIZE=500
CHUNK_OVERLAP=50
```

---

## Ports

| Service | Port |
|---------|------|
| **FastAPI Backend** | 8000 |
| **Next.js Frontend** | 3000 |
| **N8N** | 5678 |
| **EvolutionAPI** | 8080 |

---

## Key File Locations

```
E:\AI\Spartano\
├── backend/           # FastAPI app (port 8000)
│   ├── main.py       # FastAPI app entry
│   ├── config.py    # Settings via pydantic
│   ├── routers/     # API endpoints
│   ├── services/    # Business logic
│   └── models/      # Pydantic models
├── evy-dashboard/   # Next.js SPA (port 3000)
│   ├── src/app/     # App Router pages
│   └── src/components/ # Shared components
└── spartano-vault/  # Obsidian vault (knowledge base)
```
