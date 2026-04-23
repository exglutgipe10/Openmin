---
type: concept
title: "LLM Wiki Pattern — Karpathy"
date_created: 2026-04-22
date_updated: 2026-04-22
source_count: 2
tags: [llm, wiki, karpathy, rag, knowledge-base, compiled-knowledge, ai]
status: stable
---

# LLM Wiki Pattern — Karpathy

## TL;DR

Padrão onde um LLM **incrementalmente constrói e mantém um wiki persistente** de arquivos markdown interligados — em vez de apenas recuperar chunks de documentos a cada query (RAG tradicional).

**Diferença crucial:**
- **RAG tradicional:** recupera de raw docs a cada query, não há acumulação
- **LLM Wiki:** conhecimento é compilado uma vez e mantido atualizado. Cross-references já existem. Contradições são marcadas. Síntese já reflete tudo.

## Arquitetura (3 camadas)

### Layer 1 — Raw Sources
Documentos, PDFs, vídeos, artigos, podcasts. Fontes primárias guardadas em `raw/`. **Imutáveis** — nunca editar diretamente.

### Layer 2 — LLM Wiki (camada de compilação)
- O LLM **escreve e mantém** — não o humano
- Uploads não são apenas indexados, são **lidos e integrados**
- Atualiza entity pages, revisa topic summaries, marca contradições
- Ao adicionar nova fonte → o LLM integra no wiki existente

### Layer 3 — Interface (Obsidian + LLM side-by-side)
- LLM do lado, Obsidian do outro
- LLM faz as edições, humano navega e verifica
- Obsidian = IDE, LLM = programmer, wiki = codebase

## Quando Usar

Apropriado para contextos onde se acumula conhecimento ao longo do tempo:
- **Pessoal:** goals, health, psychology, self-improvement
- **Research:** papers, artigos, relatórios — síntese evolving
- **Business/Team:** internal wiki alimentada por Slack, meetings, docs
- **Competitive analysis, due diligence, trip planning, course notes**

## Comparação: Antes vs. Depois

### Antes (RAG tradicional)
```
Fontes → embedding → vector DB → retrieve chunks → LLM responde
Problema: não há acumulação, a cada pergunta rediscover everything
```

### Depois (LLM Wiki pattern)
```
Fontes → LLM lê e compila → wiki persistentemente atualizado
       → usuário query → LLM já sabe, responde direto
       → nova fonte → LLM integra e atualiza wiki
```

## Implementação no Cérebro Spartano

| Componente | Implementação |
|-----------|--------------|
| **Raw sources** | `raw/Anotações/` (~298 arquivos) |
| **Wiki layer** | `wiki/concepts/`, `wiki/entities/`, `wiki/sources/` |
| **LLM compiler** | Hermes Agent / Evy |
| **Interface** | Obsidian vault |
| **RAG fallback** | Backend FastAPI com vector DB (pendente) |

## Status Atual

| Componente | Status |
|-----------|--------|
| Vault existe com estrutura básica | ✅ |
| Hermes Agent disponível | ✅ |
| LLM Wiki pattern implementado | ✅ |
| Backend de ingestão (FastAPI) | ❌ Não existe |
| Capivara configurado | ❌ Não |

## Fonte

- Gist: <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>
- [[wiki/sources/LLM-Wiki-Karpathy-Video-Oqt8mvLa5Jg]] — Vídeo original Julian Goldie SEO

## Backlinks

- [[wiki/concepts/cross-session-protocol]] — CSP que usa o LLM Wiki
- [[wiki/concepts/segundo-cerebro]] — Second Brain como predecessor conceitual
- [[wiki/sources/Agencia-Spartana-Compilacao]] — Compilação que seguiu o pattern
