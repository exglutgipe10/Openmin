---
type: concept
title: "Workflow"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 0
tags:
  - automacao
  - fluxo
  - n8n
  - no-code
  - processos
  - workflow
status: draft---


# Workflow

## TL;DR

Sequência automatizada de ações e decisões que substitui processos manuais重复执行. Workflow é a formalização de um fluxo como código ou configuração de ferramenta.

## O que é?

Um **workflow** é um fluxo de trabalho **formalizado e automatizado** — definido em ferramentas como n8n, Make, Zapier ou código — que executa uma sequência de ações sem intervenção manual a cada execução.

Diferença:
- **Processo** — descrito em documento ou mentalmente
- **Workflow** — implementado como automação executável

## Workflows na Stack Spartana

### n8n — Workflow Engine

Ferramenta no-code/low-code para criar automações entre serviços.

**Casos de uso:**
- Follow-up automático de leads
- Envio de mensagens via EvolutionAPI
- Sincronização entre CRM e planilhas
- Notificações em canais

Ver [[raw/Anotações/N8N]] e [[raw/Anotações/Sistemas de Workflow]].

### Fluxo de Follow-up

```
Lead criado → Wait 24h → Check response → [Sim: marcar quente] / [Não: enviar follow-up] → Wait 48h → Check → [Max tentativas: arquivar]
```

Implementado em [[raw/1. Projetos/backend/n8n/follow-up-workflow.json]].

## Backlinks

- [[wiki/concepts/fluxo]] — Fluxo (conceito base)
- [[wiki/concepts/processo]] — Processo (etapas que o workflow automatiza)
- [[wiki/concepts/sistemas]] — Sistemas (conjunto que inclui workflows)
- [[wiki/concepts/automacoes]] — Automações (sinônimo prático de workflow)
- [[wiki/concepts/automacao-de-atendimento]] — Automação de Atendimento

## Fontes

- [[raw/Anotações/N8N]]
- [[raw/Anotações/Sistemas de Workflow]]
- [[raw/Anotações/Automações]]
- [[raw/1. Projetos/backend/n8n/follow-up-workflow.json]]
- [[raw/Anotações/Stack Digital]]
