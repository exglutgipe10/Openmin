---
type: concept
title: "Bots de WhatsApp"
date_created: 2026-04-22
date_updated: 2026-04-22
source_count: 1
tags: [bots, whatsapp, automacao, atendimento, ia, evolutionapi, n8n]
status: draft
---

# Bots de WhatsApp

## TL;DR

Programas automatizados que interagem com usuários pelo WhatsApp — respondendo perguntas, executando tarefas e guiando conversas via **Evolution API**. São recepcionistas digitais 24/7.

## Stack Spartana

- **EvolutionAPI** — gateway WhatsApp (self-hosted)
- **n8n** — workflows de automação
- **Hermes Agent** — kernel de IA para inteligência

## Casos de Uso

| Caso | Descrição |
|------|-----------|
| Qualificação de lead | Perguntas iniciais para classificar interesse |
| Agendamento | Marcar consultas/serviços automaticamente |
| Follow-up | Lembretes automáticos pós-interação |
| Suporte 24/7 | Atendimento fora do horário |
| Captura de dados | Coleta de email/telefone para CRM |

## Fluxo Típico

```
Lead envia mensagem → EvolutionAPI → n8n workflow → [IA evaluation] → resposta automática / escalation
```

## Backlinks

- [[wiki/concepts/automacoes]] — automação que alimenta os bots
- [[wiki/concepts/crm]] — bots consultam CRM para personalizar
- [[wiki/concepts/funil-de-vendas]] — bots no topo do funil (lead capture)
- [[wiki/sources/No-Show-Playbook]] — follow-up automatizado

## Fonte

- [[raw/Anotações/Bots de WhatsApp]]
