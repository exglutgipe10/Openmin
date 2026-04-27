# CONTEXT.md — Phase 3: Follow-Up N8N

**Phase:** 3 | **Project:** Spartana / Caixa-Rapido-MVP
**Created:** 2026-04-23

## What This Phase Does

Implementar sequência automática de follow-up nos dias 3, 7 e 14 após o envio inicial via N8N (workflow automation).

## Context

### Current Situation
- Phase 1 (Extrair Leads) ✅ Done
- Phase 2 (Enviar Mensagens) ✅ Done
- 29 leads enviados via EvolutionAPI para ópticas em BH e Uberlândia
- N8N disponível em `http://localhost:5678`
- EvolutionAPI instance `secretaria-v3` configurada

### Problem to Solve
Após envio inicial, não há sistema de follow-up. A sequência 3/7/14 dias é critical para converter leads que não responderam ao primeiro contato.

### Scope

**In Scope:**
- N8N workflow que dispara nos Días 3, 7, 14
- Templates de mensagem para cada dia
- Tracking de status: PENDING → SENT → RESPONDIDO
- Log de follow-ups enviados

**Out of Scope:**
- Integração com CRM PostgreSQL (Phase 4)
- WhatsApp inbound (respostas do cliente)
- Multi-channel (só WhatsApp)

## Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FUP-01 | Workflow N8N follow-up | HIGH |
| FUP-02 | Scripts Dia 3, 7, 14 | HIGH |
| FUP-03 | Rastrear status | HIGH |

## Success Criteria

1. Workflow N8N ativo e testado
2. Follow-ups programados para Dia 3, 7, 14
3. Status atualizado: PENDING → SENT → RESPONDIDO

## Key Decisions Pending

1. **N8N Approach:** Cron-based (schedule trigger) vs event-based?
2. **Template variants:** Mensagem diferente para cada dia ou mesma com variação?
3. **Tracking:** PostgreSQL (Phase 4) ou planilha temporária?

## Research Sources

- `E:\AI\Spartano\Openmind\.planning\research\` — Architecture, STACK
- N8N workflows existentes em: `E:\AI\Spartano\Openmind\backend\n8n\`

## Open Questions

1. N8N está rodando localmente ou remoto?
2. Como o N8N vai saber quais leads já receberam follow-up dia 3 vs dia 7?
3. Precisa de API endpoint para consultar status dos leads?
