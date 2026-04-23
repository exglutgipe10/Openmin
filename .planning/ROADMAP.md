# ROADMAP.md — Caixa-Rapido-MVP

**Version:** 1.0 | **Date:** 2026-04-15 | **Granularity:** Coarse

## Overview

| Metric | Value |
|--------|-------|
| Phases | 4 |
| Requirements | 18 |
| Timeline | ~5 dias (meta 20/04) |

---

## Phase 1 — Extrair Leads

**Goal:** Conseguir lista de 20-30 ópticas com telefones válidos em BH, Uberlândia, JF

### Requirements
- PROS-01: Extrair ópticas BH via Apify
- PROS-02: Extrair ópticas Uberlândia via Apify
- PROS-03: Extrair ópticas JF via Apify
- PROS-04: Coletar telefones válidos
- PROS-05: Classificar por score de calor
- PROS-06: Gerar leads.csv

### Success Criteria
1. 20-30 líneas en leads.csv
2. Teléfonos válidos (no XXXX)
3. Score de calor asignado
4. Ciudades: BH + Uberlândia + JF

---

## Phase 2 — Enviar Mensagens

**Goal:** Enviar mensagens para 10 leads qualificados via EvolutionAPI

### Requirements
- ENV-01: Usar envios.py
- ENV-02: Template "7 de 10 ópticas"
- ENV-03: Delay 30s
- ENV-04: Log com message_id

### Success Criteria
1. 10 mensajes enviados
2. Sin bloqueos de API
3. Log com message_id gravado
4. Sem erros de telefone

---

## Phase 3 — Follow-Up

**Goal:** Implementar sequência 3/7/14 dias via N8N

### Requirements
- FUP-01: Workflow N8N follow-up
- FUP-02: Scripts Dia 3, 7, 14
- FUP-03: Rastrear status

### Success Criteria
1. Workflow N8N ativo
2. Follow-upsprogramados para Dia 3, 7, 14
3. Status atualizado: PENDING → SENT → RESPONDIDO

---

## Phase 4 — CRM Simples

**Goal:** Criar PostgreSQL para tracking

### Requirements
- CRM-01: Criar schema PostgreSQL
- CRM-02: Tabela envios
- CRM-03: Tabela followups
- CRM-04: View do funil

### Success Criteria
1. PostgreSQL conectado
2. Dados persistidos
3. Query para ver status

---

## Summary

| Phase | Name | Requirements | Days |
|-------|------|--------------|------|
| 1 | Extrair Leads | 6 | 1-2 |
| 2 | Enviar Mensagens | 4 | 1 |
| 3 | Follow-Up | 3 | 1-2 |
| 4 | CRM Simples | 4 | 1 |

**Total:** ~5 dias | **Meta:** 1-2 vendas até 20/04
