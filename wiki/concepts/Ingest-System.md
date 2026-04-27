---

tipo: conceito
criado: 2026-04-20
atualizado: 2026-04-20
source_count: 0
tags: [system, backend, ingest, rag, pipeline]
stack: [FastAPI, spaCy, sentence-transformers, Supabase]
---

# Ingest System — Pipeline de Ingostão de Conhecimento

> **Definição:** Sistema de captura e processamento de conteúdo (PDF, áudio, texto, URL) para alimentar a base de conhecimento do Spartano.

---

## 1. Arquitetura do Sistema

```
┌─────────────────────────────────────────────────────────────┐
│  FastAPI Backend (port 8000)                                 │
│  ├── /ingest — PDF/Audio/URL processing                    │
│  ├── /rag — Semantic search                                │
│  └── /embeddings — Vector sync                             │
└─────────────────────────────────────────────────────────────┘
```

### Endpoints do Router `/ingest`

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/ingest/file` | Upload PDF/DOCX |
| POST | `/ingest/audio` | Upload audio |
| POST | `/ingest/text` | Raw text |
| POST | `/ingest/url` | URL content |
| GET | `/ingest/jobs/{id}` | Job status |
| SSE | `/ingest/stream/{id}` | Real-time progress |

### Stack Tecnológica

| Component | Technology | Purpose |
|-----------|------------|---------|
| FastAPI Main | FastAPI + uvicorn | Vault routes, RAG, embeddings, ingest |
| spaCy | Portuguese NER | Entity extraction during ingestion |
| sentence-transformers | Semantic embeddings | Knowledge graph construction |
| pandas | Data analysis | Vault metrics, agent performance tracking |
| Supabase | PostgreSQL + pgvector | Vector storage, RAG |

---

## 2. Fluxo de Ingestão

```
Fontes brutas (raw/)
        │
        ▼
   Ingestão (scripts/ingestor.py)
        │
        ├── Mark com <!-- ingested -->
        └── Append-only (NUNCA editar raw)
        │
        ▼
   Wiki processado (wiki/)
        │
        ├── Frontmatter YAML obrigatório
        ├── Entidades extraídas (spaCy)
        └── Embeddings gerados
        │
        ▼
   Camada compilada (MOCs, summaries)
        │
        ▼
   RAG Query ← Hermes Agent
```

### Princípios Karpathy (Raw/Wiki/Outputs)

- **raw/** — Imutável. Fonte de verdade. Marcado com `<!-- ingested -->`
- **wiki/** — Compilações, MOCs, notas atômicas. YAML frontmatter obrigatório
- **Outputs/** — Resumos, ações, resultados de agentes

---

## 3. Padrões de Ingestão

### Frontmatter Obrigatório

```yaml
---
tipo: conceito|nota|processo|entidade
criado: YYYY-MM-DD
atualizado: YYYY-MM-DD
tags: [tag1, tag2]
fonte: manual|agent|ingestion
agente_criador: orion
links_relacionados: [[note-id]]
---
```

### Status de Nota

```yaml
status: ativo|revisao|arquivado
embedding_sync: true|false
```

### Regras de Ingostão

1. **Append-only** — nunca editar raw sources
2. **Frontmatter obrigatório** — antes de qualquer task de ingest
3. **5-min poll interval** — balanced entre responsividade e custo
4. **Budget guardrails** — auto-throttle 75%, auto-block 90%

---

## 4. Pipeline de NLP (Phase 2+)

Para v1.3, o IntelligenceService adiciona:

```
NLP pipeline (spaCy)
    │
    ├── Entity extraction (PERSON, ORG, LOC)
    └── Relationship detection
            │
            ▼
    Knowledge graph (networkx)
            │
            ▼
    Semantic analysis (sentence-transformers)
            │
            ▼
    Relationship discovery
```

---

## 5. Features por Fase

### Phase 1 (MVP)
- [x] Universal ingestion (PDF, text) — enables knowledge capture
- [ ] Semantic search via RAG — knowledge retrieval by meaning
- [ ] Embedding sync

### Phase 2 (Intelligence)
- [ ] spaCy NER entity extraction
- [ ] sentence-transformers semantic analysis
- [ ] Intent parsing (Hermes routes natural language)

### Phase 3+ (Scale)
- [ ] Video/audio ingestion pipeline
- [ ] Knowledge gap detection
- [ ] Cross-agent context sharing

---

## 6. Anti-Patterns

### Anti-Pattern 1: Editar raw/sources
**O que:** Editar arquivos em `raw/sources/` diretamente.
**Por que ruim:** Quebra o princípio de imutabilidade. Raw sources são a fonte de verdade.
**Solução:** Marcar como ingested, criar wiki pages, deixar LLM manter a camada compilada.

### Anti-Pattern 2: Query Contra Raw Sources
**O que:** Fazer RAG query diretamente contra raw sources.
**Por que ruim:** Raw é imutável mas não é otimizado para retrieval.
**Solução:** Query contra wiki processado com embeddings.

---

## 7. Vault Keeper Integration

```
scripts/ingestor.py (Phase 1.2)
    │
    ├── 5-min polling interval
    ├── MD/TXT/CSV support
    └── <!-- ingested --> marking

hermes/config.yaml
    │
    ├── Claude Code runtime
    └── Paperclip integration

hermes/budget.yaml
    │
    ├── R$ 300/month limit
    ├── Auto-throttle at 75%
    └── Auto-block at 90%
```

---

## 8. Arquivos-Chave

| Arquivo | Função |
|---------|--------|
| `scripts/ingestor.py` | Polling e ingestão de arquivos |
| `backend/routers/ingest.py` | API endpoints de ingest |
| `backend/models/ingest.py` | Pydantic models |
| `backend/routers/rag.py` | Semantic search |
| `backend/routers/embeddings.py` | Vector sync |

---

## Relacionado

- [[wiki/entities/organizacoes/agencia-spartana]] — contexto do projeto
- [[wiki/questions/spartano-vault]] — arquitetura do vault
- [[wiki/concepts/MOC-Tecnologia-IA]] — stack técnica completa
- [[wiki/concepts/paperclip-org-spartana]] — management layer
