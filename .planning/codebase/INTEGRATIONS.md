# INTEGRATIONS.md — Spartano Brain

**Mapped:** 2026-04-15
**Focus:** External Integrations

---

## AI & Vector Store

### Google Gemini
- **Purpose:** Text embeddings for RAG
- **Model:** `gemini-embedding-2-preview`
- **Dimensions:** 768
- **Env var:** `GEMINI_API_KEY`
- **Usage:** Chunk text → embed → store in Pinecone

### Pinecone
- **Purpose:** Vector similarity search
- **Index:** `spartano-brain`
- **Endpoint:** `https://will-transcribe-h6t25iu.svc.aped-4627-b74a-pinecone.io`
- **Env var:** `PINECONE_API_KEY`
- **Namespaces:** books, meetings, concepts, clients, strategies, quick

---

## Communication

### EvolutionAPI (WhatsApp)
- **Purpose:** Send WhatsApp messages for prospeção
- **Port:** 8080
- **Instance:** `secretaria-v3`
- **API Key env:** Hardcoded in scripts (not recommended for production)
- **Endpoints used:**
  - `POST /message/sendText/secretaria-v3`
  - `POST /message/sendMedia/secretaria-v3`

### N8N (Workflow Automation)
- **Purpose:** Orchestrate prospeção workflows
- **Port:** 5678
- **Webhooks used:**
  - `POST /webhook/pesquisa-otica`
  - `POST /webhook/enviar-mensagem`
  - `POST /webhook/scrape-gmaps`

---

## File Storage

### Obsidian Vault
- **Path:** `E:\AI\Spartano\spartano-vault`
- **Access:** Local filesystem (WSL `/mnt/e/`)
- **Structure:** Karpathy-style atomic notes
- **Folders:** 00-INBOX, 01-MAPS, 02-PERMANENT, 03-PROJECTS, 04-CLIENTS, 05-LEARNING, 06-TEMPLATES, 07-ARCHIVE, 09-META

---

## External APIs

| Service | Status | Notes |
|---------|--------|-------|
| Google Gemini | ✅ Active | Embeddings only |
| Pinecone | ✅ Active | Vector storage |
| EvolutionAPI | ✅ Active | WhatsApp send |
| N8N | ✅ Active | Workflows |
| Apify | ⚠️ Not configured | Google Maps scraping |
| Google Places API | ❌ Not used | Alternative to Apify |

---

## Data Flow

```
User Upload (PDF/Audio/URL)
       ↓
Backend FastAPI (port 8000)
       ↓
Extract text (pypdf2/pdfplumber)
       ↓
Gemini Embedding
       ↓
Pinecone Vector Store
       ↓
Obsidian Vault (markdown files)
```

---

## Cron / Scheduled Jobs

| Job | Frequency | Purpose |
|-----|-----------|---------|
| Vault Keeper | Every 10 min | Auto-organize INBOX |
| Embedding Sync | Every 10 min | Sync vault → Pinecone |
| Daily Digest | 8:00 AM | Morning report |
