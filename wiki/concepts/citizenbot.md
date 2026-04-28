---
type: concept
title: "CitizenBot"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 5
tags: [concept, ia, automacao, whatsapp, bot, atendimento, citizen-ai]
status: draft
---

# CitizenBot

> Plataforma/framework de bot de atendimento via WhatsApp com IA integrada, capaz de interpretar mensagens de texto e áudio, qualificar leads e direcioná-los para reunião de descoberta — sem programação (no-code).

## Key Concepts

- **Definição**: Bot de WhatsApp com IA que entende linguagem natural e simula um atendente humano para pré-qualificar leads antes de envolvê-los com um vendedor.
- **Diferencial sobre fluxos tradicionais**: Fluxos fixos ("aperte 1, 2...") vs. atendimento humanizado por IA que interpreta contexto e se adapta.
- **Stack tecnológico**: Supabase (banco de dados), Dify (motor de IA), EvolutionAPI + N8N (automação de fluxos), WhatsApp como canal.
- **Funcionalidades centrais**:
  - Entende mensagens de texto agrupadas e reconhece áudios enviados pelo usuário
  - Utiliza IA para interpretar intenção da mensagem
  - Armazena dados essenciais (nome, cidade, nicho) no Supabase automaticamente
  - Segue fluxo inteligente de perguntas adaptadas (não repete o que já foi respondido)
  - Permite transferência para atendente humano a qualquer momento
  - **Não revela preço** — força passagem para reunião de descoberta (negociação de valor)
- **Monetização**: Serviço mensal recorrente (R$200-400/mês por bot WhatsApp automatizado) + setup inicial customizável.
- **Nichos aplicáveis**: Lojas de carros, clínicas médicas, restaurantes/delivery, academias, e-commerces, salões/babearias, oficinas, imobiliárias, escolas, pet shops, hotéis — qualquer setor com atendimento.

## Framework/Method

Ciclo de operação do CitizenBot:

1. **Captura**: Lead envia mensagem ou áudio no WhatsApp.
2. **Interpretação**: IA entende intenção e contexto — identifica nicho, perfil, necessidade.
3. **Qualificação**: Faz perguntas adaptadas em sequência inteligente, coletando dados úteis.
4. **Armazenamento**: Dados salvos automaticamente no Supabase (CRM leve).
5. **Qualificação final**: Se pronto para conversa de vendas → transfere para vendedor; se não pronto → nurture automatizado.
6. **Regra de ouro**: Nunca revela preço no bot — o preço é negociado na reunião de descoberta com humano.

**Integração com automações**: O bot é o primeiro ponto de contato que alimenta todo o fluxo de vendas via N8N e CRM.

## Related sources
- [[wiki/sources/anotacoes/citizenai-aula-01-objetivo-do-projeto-e-publico-alvo|CitizenAI - Aula 01]] — Visão geral do projeto
- [[wiki/sources/anotacoes/citizenai-aula-02-nichos-que-voce-pode-explorar|CitizenAI - Aula 02]] — Nichos aplicáveis
- [[wiki/sources/anotacoes/citizenai-aula-04-testando-um-bot-de-pre-agendamento|CitizenAI - Aula 04]] — Funcionalidades e fluxo do bot
- [[wiki/sources/anotacoes/citizenai-checkpoint-do-conhecimento-001|CitizenAI Checkpoint 001]] — Checkpoint de conhecimento
- [[wiki/sources/anotacoes/citizenai-checkpoint-do-conhecimento-002|CitizenAI Checkpoint 002]] — Checkpoint de conhecimento
- [[wiki/sources/anotacoes/citizenai-checkpoint-do-conhecimento-003|CitizenAI Checkpoint 003]] — Checkpoint de conhecimento
- [[wiki/sources/anotacoes/citizenai-checkpoint-do-conhecimento-004|CitizenAI Checkpoint 004]] — Checkpoint de conhecimento
