# Cérebro Spartano — Status

**Actualizado:** 2026-04-15
**Versão:** 1.0

---

## Estado dos Componentes

| Componente | Status | Detalhes |
|------------|--------|----------|
| **Pinecone Index** | ✅ Pronto | `spartano-brain` — 768 dims, cosine |
| **Gemini Embeddings** | ✅ API disponível | `gemini-embedding-2-preview` |
| **Obsidian Vault** | ✅ Estrutura base | spartano-vault/ |
| **evy-dashboard** | ⚠️ Incompleto | Frontend Next.js 14, backend FastAPI pronto em `/backend/` — integração pendente |
| **Backend FastAPI** | ✅ Criado | `/mnt/e/AI/Spartano/backend/` — porta 8000, 3 routers, services completos, health OK, deps instaladas |
| **Vault Keeper Agent** | ❌ Não existe | Agente de curadoria |
| **NotebookLM MCP** | ✅ Autenticado | Profile default ativo, 34 notebooks, cron monitor semanal |

---

## Stack Técnica

```
Embedding:    Gemini gemini-embedding-2-preview (768 dims, MRL)
Vector DB:   Pinecone — spartano-brain
              Endpoint: https://will-transcribe-h6t25iu.svc.aped-4627-b74a-pinecone.io
Vault:       Obsidian — E:\AI\Spartano\spartano-vault
Frontend:    Next.js 14 — E:\AI\Spartano\evy-dashboard (porta 3000)
Backend:     FastAPI — /mnt/e/AI/Spartano/backend/ (porta 8000) ✅
Orchestrator: Hermes Agent (porta 8002)
Agent Dev:   Claude Code + AIOX-GOD-MODE
```

---

## Namespaces Pinecone

| Namespace | Conteúdo |
|-----------|----------|
| `bootcamp/` | Bootcamp Lucas Felix |
| `sdr/` | Prospecção, scripts, ICP |
| `vendas/` | Reunião de vendas, objeções |
| `clientes/` | Cases, briefings |
| `gestao/` | Gestão de agência |
| `concepts/` | Conceitos atómicos (ICP, GJC, etc.) |
| `reunioes/` | Transcrições de reuniões |
| `audio/` | Transcrições de áudio |

---

## Progresso por Fase

### Fase 1 — Foundation
- [x] Obsidian Vault estrutura
- [x] Pinecone index criado
- [x] Gemini embeddings testado
- [x] Backend FastAPI — ✅ criado em `/mnt/e/AI/Spartano/backend/`, rodando na porta 8000
- [x] Backend: módulo de ingestão PDF/áudio
- [x] Backend: integração Gemini embeddings
- [x] Backend: upsert/retrieve Pinecone
- [ ] Frontend: página de ingestão (integração com backend pendente)
- [ ] Frontend: dashboard home (integração com backend pendente)
- [ ] API keys no .env (GEMINI_API_KEY, PINECONE_API_KEY)

### Fase 2 — Intelligence
- [ ] Vault Keeper agent
- [ ] Hermes chat com RAG
- [ ] Frontend: Vault Explorer
- [ ] Frontend: Graph View
- [ ] Pipeline de vídeo

### Fase 3 — Orchestration
- [ ] Integração AIOX
- [ ] 12 skills do Hermes
- [ ] SDR agent com contexto vault
- [ ] Pipeline comercial

### Fase 4 — Self-Optimization
- [ ] Feedback loops
- [ ] Confidence scoring
- [ ] PWA + offline
- [ ] Cron sync automation

---

## Notas Importantes

- Backend FastAPI criado e rodando — **API keys pendentes** no .env
- Whisper local não funciona neste ambiente (sem CUDA) — usar Claude Code Windows
- 2 PDFs do Bootcamp ainda por extrair
- Notas do Bootcamp precisam de curadoria (partidas em notas atómicas)
- Backend rodando em background (PID 22639), porta 8000
- Para iniciar manualmente: `cd /mnt/e/AI/Spartano/backend && python3 -m uvicorn main:app --host 0.0.0.0 --port 8000`

---

## Próximos Passos

1. ~~**Backend FastAPI** — criar estrutura base~~ ✅
2. **Inserir API keys** — GEMINI_API_KEY e PINECONE_API_KEY no `.env`
3. **Testar ingestion real** — upload PDF pelo Swagger (`/docs`) ou pelo frontend
4. **Curar notas do Bootcamp** — partir em notas atómicas
5. **Testar pipeline completo** — PDF → vault → Pinecone → RAG query
6. **Integrar frontend** — conectar pages Next.js ao backend na porta 8000
7. **Criar Vault Keeper agent**

---

##Ligações
- [[wiki/Cerebro-Spartano-Status]] (este ficheiro)
- [[William-Magela]] — perfil do utilizador
- [[Evy-Identidade]] — identidade da agente
- [[LLM-Wiki-Pattern]] — patrón de conhecimento
