---
type: question
title: "Spartano Telegram"
date_created: 2026-04-20
date_updated: 2026-04-28
source_count: 2
tags: [telegram, communication, bot, spartano, william]
status: open
---

# Spartano Telegram

## Status

**SETUP NÃO DOCUMENTADO — NECESSITA RESEARCH**

A comunicação com William é feita via Telegram (referenciado em evy.md) mas não há documentação de setup no vault.

## Referências

- [[wiki/entities/organizacoes/evy]] — usa para comunicação com William
- [[wiki/Cerebro-Spartano-Status]] — EvolutionAPI (WhatsApp) documentado, Telegram não aparece

## O que se sabe

### Comunicação via Telegram
- Evy se comunica com William via Telegram
- É o canal principal de comunicação com o BDR do Caixa-Rápido

### O que NÃO se sabe (gap de documentação)
- Qual bot Telegram está em uso (BotFather token?)
- Configuração de webhook
- Como o Hermes Agent conecta ao Telegram API
- Se existe algum bot específico ou é Telegram direto

### Histórico: EvolutionAPI vs Telegram
- **EvolutionAPI** (port 8080): WhatsApp para automação de prospecção
- **Telegram**: Comunicação direta com William (pessoa)

## Questões em Aberto

- [ ] Qual bot Telegram está configurado?
- [ ] Há documentação do bot token?
- [ ] Como Evy/Hermes envia mensagens via Telegram?
- [ ] O setup está em .env ou em outro lugar?

## Próximo Passo

Pesquisar se existe documentação de setup do Telegram bot em algum lugar do vault ou se precisa ser criado do zero.