---
type: source
title: "CitizenAI - Aula 04 - Testando um Bot de Pre-Agendamento"
source_file: "../raw/Anotações/CitizenAI - Aula 04 - Testando um Bot de Pré-Agendamento.md"
source_url: ""
author: ""
date_published: 2025-04-29
date_ingested: 2026-04-28
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [anotacao, citizenai, bot, pre-atendimento, whatsapp, supabase, dify]
status: draft
---

## Resumo

Aula pratica sobre como funciona o bot de pre-atendimento do CitizenAI. O bot simula um atendente humano para qualificar leads antes de envolve-los com um vendedor.

## Funcionalidades do Bot

- Entende mensagens de texto agrupadas
- Reconhece audios enviados pelo usuario
- Utiliza IA para interpretar intencao da mensagem
- Armazena dados essenciais (nome, cidade, nicho, etc.) no Supabase
- Segue fluxo inteligente de perguntas adaptadas
- Permite transferencia para atendente humano a qualquer momento
- Nao revela preco de imediato - força passagem para reuniao de descoberta

## Key Claims

- O bot entende contexto da conversa e nao repete perguntas ja respondidas
- Dados sao automaticamente salvos no Supabase
- IA evita redundancias fazendo perguntas relevantes
- Cliente pode ser transferido para humano a qualquer momento
- Valor nao e revelado pelo bot - negociacao ocorre apenas apos reuniao

## Connections

- [[Automacao de Atendimento]]
- [[Fluxos conversacionais inteligentes]]
- [[Bots de WhatsApp]]
- [[Captura Inteligente de Leads]]

## Key Sources

- [[wiki/concepts/citizenbot]]