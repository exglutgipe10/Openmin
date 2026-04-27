# CONTEXT.md — Phase 4: CRM PostgreSQL

**Phase:** 4 | **Project:** Spartana / Caixa-Rapido-MVP
**Created:** 2026-04-23

## What This Phase Does

Criar PostgreSQL simples para tracking do funil de prospecção: envios e follow-ups.

## Context

### Current Situation
- Phase 1 (Extrair Leads) ✅ Done
- Phase 2 (Enviar Mensagens) ✅ Done
- Phase 3 (Follow-Up) ◐ In Progress (N8N)
- Leads em: `E:\AI\Spartano\leads_envio.csv` (29 leads)

### Problem to Solve
Sem banco de dados, não há forma consistente de trackear:
- Quais leads já receberam mensagem
- Status de cada follow-up
- Taxa de resposta por cidade/tipo de óptica

### Scope

**In Scope:**
- PostgreSQL schema (envios + followups)
- Conexão via Python/psycopg2
- CRUD básico (insert, update status, query)
- View para funil

**Out of Scope:**
- Dashboard web (usar psql direct)
- ORM complexo (SQL raw é suficiente para MVP)
- Migração de dados existentes

## Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| CRM-01 | Schema PostgreSQL | HIGH |
| CRM-02 | Tabela envios | HIGH |
| CRM-03 | Tabela followups | HIGH |
| CRM-04 | View do funil | MEDIUM |

## Success Criteria

1. PostgreSQL conectado e schema criado
2. Dados persistidos (CRUD funcionando)
3. Query para ver status do funil

## Key Decisions Pending

1. **PostgreSQL:** Local (Docker) ou remoto (Neon/Supabase)?
2. **Connection:** psycopg2 ou SQLAlchemy?
3. **Existing data:** Importar leads_envio.csv ou começar vazio?

## Technical Notes

- EvolutionAPI guarda message_id de cada envio
- N8N vai fazer INSERT into followups após cada follow-up
- Status flow: PENDING → SENT → RESPONDIDO / SEM_RESPOSTA / ERRO

## Research Sources

- `E:\AI\Spartano\Openmind\.planning\research\ARCHITECTURE.md` — Dara (data-engineer) recommendations
- EvolutionAPI docs para message_id tracking
