---
type: concept
title: "Arquitetura"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 1
tags: [arquitetura, sistemas, design, bots, automacao]
status: draft
---

# Arquitetura

## TL;DR

**Arquitetura** é a forma como as **partes internas de um sistema são organizadas e conectadas** para funcionar de forma eficiente, inteligente e escalável. Em bots: cada componente (entrada, cérebro, memória, IA) tem uma função específica e juntos formam o comportamento inteligente.

## Conceito

Arquitetura de sistemas é o **conjunto organizado de ferramentas e conexões** que faz um sistema funcionar de forma automatizada e inteligente.

Na prática, é como projetar um edifício: você define a estrutura antes de construir, considerando quais ambientes existem, como se conectam e como vão escalar.

## Arquitetura de Bots (Stack Spartano)

| Função | Ferramenta | O que faz |
|--------|------------|-----------|
| Entrada/Saída | API Evolution / WhatsApp | Recebe e envia mensagens |
| Automação e Fluxo | N8N | Decide o que fazer com cada mensagem |
| Inteligência (IA) | OpenAI / Dify / Gemini | Interpreta texto, gera respostas |
| Armazenamento | Supabase / PostgreSQL | Guarda dados do cliente e histórico |
| Hospedagem | Railway / Digital Ocean | Roda tudo em servidores |
| Monitoramento | Dify Cloud | Histórico e consumo de tokens |

## Metáforas

**Teatro de bastidores**: O que o público vê (a conversa) é só a ponta. Atrás tem:
- Roteirista = IA
- Diretor = N8N
- Cenário = banco de dados
- Som = API do WhatsApp

**Corpo humano automatizado**:
- Boca = WhatsApp API
- Cérebro = N8N
- Memória = Supabase
- Coração IA = OpenAI / Gemini

## Princípios de Boa Arquitetura

1. **Separação de responsabilidades** — cada parte faz uma coisa bem feita
2. **Escalabilidade** — a estrutura suporta crescimento sem refazer tudo
3. **Resiliência** — se uma parte falha, o sistema não quebra
4. **Observabilidade** — você consegue monitorar o que acontece

## Conexões

- [[wiki/concepts/bots-whatsapp]] — Bots de WhatsApp
- [[wiki/concepts/automacao-de-atendimento]] — Automação de Atendimento
- [[wiki/concepts/api]] — API (Interface de Programação de Aplicações)
- [[wiki/concepts/webhook]] — Webhook (comunicação event-driven)
- [[wiki/concepts/stack]] — Stack Digital (conjunto de ferramentas)
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N Workflows

## Fonte

- [[raw/Anotações/Arquitetura de Bots]] — Fonte primária

## Backlinks

- [[wiki/concepts/bots-whatsapp]] — usa arquitetura para organizar fluxo de bot
- [[wiki/concepts/automacao-de-atendimento]] — depende de arquitetura bem definida