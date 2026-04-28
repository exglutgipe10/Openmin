---
type: question
title: "Spartano Vault"
date_created: 2026-04-20
date_updated: 2026-04-28
source_count: 2
tags: [vault, architecture, spartano, karpathy, wiki, knowledge-base]
status: redirect
---

# Spartano Vault

## Status

**REDIRECIONAMENTO**

Consulte os documentos de arquitetura completos listados abaixo. Esta página é um hub/resumo.

## Documentação Principal

| Documento | Conteúdo |
|-----------|----------|
| [[wiki/concepts/spartano-intelligence]] | Sistema completo Spartano Intelligence (Modules 1-8) |
| [[wiki/concepts/Ingest-System]] | Pipeline de ingest (FastAPI + spaCy + pgvector) |
| [[.planning/research/ARCHITECTURE]] | Arquitetura do sistema de agentes (Paperclip/Hermes/Claude Code) |

## Arquitetura Karpathy Pattern

```
raw/           → Fontes immutable (human-curated)
  └─ attachments/, PDFs, artigos, transcripts

wiki/          → Knowledge graph agent-maintained
  └─ concepts/, entities/, sources/, questions/
  └─ sources/projetos/, sources/livros/, sources/agents/

outputs/       → Artifacts gerados (não版本控制)
```

## Estrutura do Vault

- **Location:** `/mnt/e/AI/Spartano/spartano-vault/` (per evy.md)
- **Tecnologia:** Obsidian + Pinecone (768 dims) + Gemini embeddings
- **Namespaces Pinecone:** bootcamp/, sdr/, vendas/, clientes/, gestao/, concepts/, reunioes/, audio/
- **FastAPI backend:** port 8000
- **Next.js frontend:** port 3000
- **Hermes Agent:** port 8002

## Componentes

| Componente | Status | Observação |
|------------|--------|------------|
| [[wiki/entities/organizacoes/evy]] | Ativo | Orquestrador principal |
| Vault Keeper | ❌ Não existe | Pendente implementação |
| Pinecone index | Ativo | spartano-brain, 768 dims |
| NotebookLM MCP | Configurado | Research |
| Hermes Agent | Ativo | port 8002 |

## Questões em Aberto

- [ ] Vault Keeper precisa ser implementado (auto-evolution)
- [ ] API keys ainda pendentes em .env