---
type: source
title: "API (Interface de Programação de Aplicações)"
source_file: "../raw/Anotações/API (Interface de Programação de Aplicações).md"
source_url:
author:
date_published:
date_ingested: 2026-04-28
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [anotacoes, api, automacao, n8n]
status: draft
---

## TL;DR

Uma API é um conjunto de portas e comandos que um sistema oferece para outros sistemas interagirem com ele. No n8n, permitem pegar dados, enviar informações ou executar ações em outros serviços (Gmail, Trello, Notion etc.). Metáfora: cardápio de restaurante.

## Key Claims

1. **Definição** — Conjunto de portas e comandos que permitem interação entre sistemas.
2. **Uso no n8n** — Permite integração com Gmail, Trello, Notion, Google Sheets, Stripe, bancos de dados remotos.
3. **Metáfora do Cardápio** — Você (cliente) não entra na cozinha. Olha o cardápio (API), faz o pedido (requisição), recebe o prato pronto (resposta).

## Applications

- Enviar dados para planilha Google Sheets via API
- Consultar status de pagamentos (Stripe)
- Puxar informações de banco de dados remoto
- Integrar múltiplos sistemas com n8n

## Concepts

- [[automacoes]]
- [[n8n]]
- [[segundo-cerebro]]
- [[api]]

## Open Questions

- Quais integrações via API são mais comuns no contexto de automação de atendimento?
