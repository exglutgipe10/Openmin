---

type: concept
title: "Squad Spartana"
date_created: 2026-04-20
date_updated: 2026-04-22
source_count: 8
tags: [squad, agentes, automacao, stack, hermes, n8n]
status: stable

---

# Squad Spartana

_Hierarquia de agentes e stack de automação._

## Hierarquia

```text
Evy (Kernel)     — Orquestrador principal, interpreta, delega
  └── Orion (Interface) — Decide fluxo, paralelismo, squad
       ├── Enxame (Sub-agentes) — Execução de tarefas
       └── Atlas/Rex (Ops) — Infra e automação
```

A [[wiki/entities/organizacoes/evy]] detalha a persona — é a Evy que opera no topo dessa hierarquia.

## Stack de Agentes

| Agente | Função | Status |
| :--- | :--- | :--- |
| **Hermes Agent** | Orquestrador principal (Evy) | ✅ Ativo |
| **OpenClaude (MiniMax M2.7)** | Executor de tarefas delegadas | ✅ Configurado |
| **Claude Code** | Coding agent (Windows) | ✅ Disponível |
| **NotebookLM** | Memória de longo alcance | ✅ Conectado |
| **Browserbase** | Web scraping e automação | ✅ Configurado |

## Automação (n8n)

- Workflows de prospecção
- Integração WhatsApp Business
- CRM e follow-up automatizado
- **Bloqueio:** conexão WSL ↔ Windows (documentado em [[wiki/concepts/MOC-Tecnologia-IA]])

## Tecnologias

```text
n8n          — Automação de workflows
Supabase     — Banco + auth
Docker       — Containerização
Browserbase  — Scraping via CDP
Pinecone     — Vector DB para RAG
Obsidian     — Vault de conhecimento (local)
NotebookLM   — Memória AI (cloud Google)
```

## Limitações Conhecidas

- n8n não acessível do WSL (conexão bloqueada)
- Whisper local não funciona (sem GPU)
- Browser morre após ~18-20 extrações consecutivas

## Delegation Matrix

```text
Tarefa técnica (código)    → Claude Code
Tarefa de pesquisa         → OpenClaude + Browserbase
Automação de workflows     → n8n (quando acessível)
Memória e conhecimento     → Obsidian vault + NotebookLM
Orquestração e decisões   → Hermes (Evy)
```

## Context para Agentes

Os agentes usam o [[wiki/concepts/llm-wiki-pattern]] — compiled knowledge do vault, não apenas retrieval. Isso significa que [[William-Magela]] configurou o vault para que o agente (Evy) leia, compile e mantenha as notas atualizadas, seguindo o [[wiki/concepts/cross-session-protocol]].
