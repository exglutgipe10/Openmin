---
type: concept
title: "Automação de Atendimento"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 2
tags: [automacao, atendimento, bots, whatsapp, ia]
status: draft
---

# Automação de Atendimento

## TL;DR

São programas automatizados que interagem com usuários, respondendo perguntas, executando tarefas e guiando conversas — sem precisar de atendimento humano direto em tempo real.

## O que é?

Uso de **tecnologias** para **responder perguntas, resolver problemas e interagir com clientes** sem precisar de um ser humano em tempo real.

Em vez de depender sempre de uma pessoa para ajudar o cliente, a empresa cria **sistemas automáticos** — como chatbots, FAQs inteligentes e assistentes virtuais — que **entendem o que o cliente precisa e resolvem sozinho** (ou encaminham para quem resolve).

O objetivo é ganhar **agilidade, eficiência e escala**, sem perder a qualidade.

## Metáfora

**"Atendente robô bem treinado"** — Um robô que trabalha no atendimento, estudou milhares de atendimentos anteriores, consegue responder perguntas comuns, guiar o cliente passo a passo e resolver problemas simples — **24 horas por dia, sem pausa**.

## Aplicações Práticas

- Chatbots em sites e WhatsApp
- Respostas automáticas em e-mail ou redes sociais
- Assistentes de voz (Alexa, Google Assistant)
- Fluxos automáticos de triagem e suporte
- Agendamento de consultas ou serviços
- Rastreamento de pedidos
- Geração de boletos ou segunda via
- Qualificação de leads em vendas

## Stack Spartana

| Tecnologia | Uso |
|-----------|-----|
| **EvolutionAPI** | Gateway WhatsApp (self-hosted) |
| **n8n** | Workflows de automação |
| **Hermes Agent** | Kernel de IA para inteligência |

## Fluxo Típico

```
Lead envia mensagem → EvolutionAPI → n8n workflow → [IA evaluation] → resposta automática / escalation
```

## Backlinks

- [[wiki/concepts/bots-whatsapp]] — Bots de WhatsApp
- [[wiki/concepts/automacoes]] — Automações
- [[wiki/concepts/experiencia-do-cliente]] — Experiência do Cliente
- [[wiki/concepts/inteligencia-artificial]] — Inteligência Artificial
- [[wiki/concepts/funil-de-vendas]] — Funil de Vendas (topo — lead capture)
- [[wiki/concepts/crm]] — CRM

## Fonte

- [[raw/Anotações/Automação de Atendimento]]
