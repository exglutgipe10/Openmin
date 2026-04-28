---
type: source
title: "CitizenAI - Aula 03 - Ferramentas utilizadas"
source_file: "../raw/Anotações/CitizenAI - Aula 03 - Ferramentas utilizadas.md"
source_url: ""
author: ""
date_published: 2025-04-29
date_ingested: 2026-04-28
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [anotacao, citizenai, ferramentas, n8n, dify, supabase, railway, api, bot]
status: draft
---

## Resumo

Aula sobre as ferramentas essenciais para montar o bot inteligente do projeto CitizenAI. Todas foram escolhidas por serem faceis de usar, baratas (ou gratuitas) e integraveis via fluxos visuais no-code/low-code.

## Ferramentas e funcoes

### API Evolution 2.0 (Voluchat)
- Ponte entre WhatsApp e sistema do bot
- Permite envio e recebimento de mensagens, audios e imagens
- Hospedada na Digital Ocean (60 dias gratis)

### N8N
- Plataforma de automacoes visuais
- Monta fluxos de conversa, integra banco de dados, IA e APIs

### Dify Cloud
- Conecta o bot a modelos de IA (GPT-4o, Gemini, Claude)
- Permite auditar conversas e ajustar prompts
- Monitora consumo de tokens por cliente

### OpenAI API
- Processa linguagem natural com GPT-4o
- Custo controlado por token

### Supabase
- Banco de dados na nuvem
- Armazena infos dos clientes, status do bot, dados operacionais

### Railway
- Servidor em nuvem para hospedar N8N, PostgreSQL e Redis
- Custo: ~US$ 5-7/mês
- Suporta ate 20 clientes sem escalar

## Custo estimado

- **Total**: US$ 20-30/mês para operar 20-30 pequenos negocios
- Railway: US$ 5-7/mês
- OpenAI: US$ 10-15/mês (ate 15 clientes)
- Digital Ocean: Grátis 60 dias, depois US$ 14/mês

## Connections

- [[No-Code]]
- [[Inteligencia Artificial]]
- [[Automacao de Atendimento]]
- [[Bots de WhatsApp]]
- [[Citizen Developer]]

## Key Sources

- [[wiki/concepts/segundo-cerebro]]