---
type: source
title: "Arquitetura de Bots"
source_file: "../raw/Anotações/Arquitetura de Bots.md"
source_url:
author:
date_published:
date_ingested: 2026-04-28
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [anotacoes, bots, arquitetura, automacao, n8n]
status: draft
---

## TL;DR

Arquitetura de bots é a forma como as partes internas de um bot são organizadas e conectadas para funcionar de forma eficiente, inteligente e escalável. Cada componente (entrada, cérebro, memória, coração de IA) tem função específica e juntas formam o comportamento inteligente.

## Key Claims

1. **Componentes Típicos** — Entrada/Saída (API Evolution/WhatsApp), Automação/Flow (N8N), Inteligência (OpenAI/Dify/Gemini), Armazenamento (Supabase/PostgreSQL), Hospedagem (Railway/Digital Ocean), Monitoramento (Dify Cloud).
2. **Metáfora do Corpo Humano Automatizado** — Boca = WhatsApp API, Cérebro = N8N, Memória = Supabase, Coração IA = OpenAI/Gemini.
3. **Metáfora do Teatro de Bastidores** — O público vê a conversa (ponta). Por trás: roteirista (IA), diretor (N8N), cenário (banco de dados), som (API WhatsApp).

## Entities

- [[N8N]]
- [[Supabase]]

## Concepts

- [[bots-whatsapp]]
- [[automacao-de-atendimento]]
- [[inteligencia-artificial]]
- [[arquitetura-de-sistemas]]

## Open Questions

- Quais são as limitações mais comuns ao escalar uma arquitetura de bot?
