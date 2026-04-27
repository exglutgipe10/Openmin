---
type: source
title: "N8N — Automação Visual de Processos"
date_created: 2025-04-29
date_updated: 2026-04-27
source_file: raw/Anotações/N8N.md
source_url: ""
author: "Growth Advisor"
date_published: 2025-04-29
date_ingested: 2026-04-27
source_count: 1
tags: [automacao, n8n, workflow, node, api, integracao, no-code]
status: stable
---

# N8N — Automação Visual de Processos

## TL;DR

O **n8n** é uma plataforma de automação visual de processos que conecta diferentes aplicativos e serviços (Gmail, Google Sheets, bancos de dados, APIs) em workflows compostos por **nós visuais**, sem necessidade de código profundo. É como um "robô estagiário" que faz tarefas repetitivas automaticamente.

## Visão Geral

Ferramenta no-code/flow-based que permite automatizar fluxos de trabalho entre aplicações. Cada etapa do fluxo é um **nó** que realiza uma tarefa específica — receber dados, processar, enviar, salvar.

## Conceitos-Chave

| Conceito | Descrição |
|----------|-----------|
| **Workflow** | Fluxo automatizado completo (vários nós conectados) |
| **Nó (Node)** | Etapa individual que executa uma tarefa específica |
| **Trigger/Gatilho** | Evento que inicia o workflow (formulário, e-mail, schedule) |
| **Webhook** | Endpoint HTTP que recebe dados externos para iniciar workflows |
| **API Integration** | Conexão com serviços externos via autenticação |

## Metáfora: Linha de Montagem Automatizada

Pense no n8n como uma **linha de montagem** em uma fábrica:
- Um nó recebe a matéria-prima (ex: dados de um formulário)
- Outro nó processa (ex: extrai um nome)
- Outro embala (ex: envia um e-mail personalizado)
- Outro registra no estoque (ex: salva no banco de dados)

Você decide a ordem e o que cada estação faz, visualmente.

## Aplicações Práticas

- Envio automático de e-mails quando algo acontece
- Integração Trello + Slack com alertas inteligentes
- Atualização de planilhas com dados de formulários
- Pipelines de dados entre APIs sem escrever código manual
- Automação de follow-up e prospecção
- Bots de WhatsApp com consulta a banco de dados

## Workflows do Projeto Caixa Rápido

O projeto de prospecção para ópticas MG utiliza n8n extensivamente:
- `01-Pesquisa-Inteligente.json` — Pesquisa de prospects
- `03-Mensagem-Envio.json` — Envio de mensagens automatizadas
- `04-Follow-Up.json` — Follow-up de conversas não convertidas

## Ferramentas Relacionadas

| Ferramenta | Diferencial |
|------------|-------------|
| **n8n** | Open-source, automação visual, altamente personalizável |
| **Make (Integromat)** | Outro visual builder, mais simples |
| **Zapier** | SaaS, mais limitado mas mais fácil |
| **Pipedrive + HubSpot** | CRMs com automações nativas |

## Conexões

- [[wiki/concepts/automacoes]] — Automações em geral
- [[wiki/concepts/bots-whatsapp]] — Bots que usam n8n
- [[wiki/sources/projetos/Caixa-Rapido]] — Workflows n8n do projeto
- [[wiki/concepts/crm]] — CRM que alimenta workflows n8n
- [[wiki/concepts/no-code-citizen-developer]] — No-code ecosystem

## Fonte

[[raw/Anotações/N8N]]

## Backlinks

- [[wiki/sources/projetos/Caixa-Rapido]] — Workflows do projeto usaram n8n
- [[wiki/concepts/crm]] — CRM é integrado com n8n no stack Spartano
- [[wiki/concepts/automacao-de-atendimento]] — Automação via n8n
