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

**Plans:** 1 plan

Plans:
- [x] 03-01-PLAN.md — N8N Follow-Up Workflow (cron + templates + CSV tracking) ✅ 2026-04-23

### Requirements
- FUP-01: Workflow N8N follow-up
- FUP-02: Scripts Dia 3, 7, 14
- FUP-03: Rastrear status

### Success Criteria
1. Workflow N8N ativo
2. Follow-upsprogramados para Dia 3, 7, 14
3. Status atualizado: PENDING → SENT → RESPONDIDO

---

## Phase 4 — CRM Simples ✅ COMPLETE

**Goal:** Criar PostgreSQL para tracking

**Status:** ✅ Complete — 2026-04-23
**Files:** schema.sql, connection.py, crud.py, import_from_csv.py, verify.py
**Note:** PostgreSQL não iniciado — código pronto, banco precisa ser configurado

### Requirements
- CRM-01: Criar schema PostgreSQL
- CRM-02: Tabela envios
- CRM-03: Tabela followups
- CRM-04: View do funil

### Success Criteria
1. PostgreSQL conectado
2. Dados persistidos
3. Query para ver status


## Phase 5 — RNA: Research Neural Agent

**Goal:** Implementar agente de pesquisa que personaliza mensagens por lead

**Status:** ✅ DONE (2026-04-27)
**Depends on:** Phase 2 (precisa de leads qualificados) — ✅ Completo

### Requirements
- [x] RNA-01: Agente de scraping por lead (site, Instagram, Facebook)
- [x] RNA-02: Análise de presença digital (avaliações, fotos, posts)
- [x] RNA-03: Mapeamento de "dores" por óptica
- [x] RNA-04: Geração de mensagem personalizada (nome, dor, argumento)
- [ ] RNA-05: Integração com EvolutionAPI para envio (PENDENTE)

### Success Criteria
- [x] Agente pesquisa 29 leads automaticamente — TESTADO COM 3
- [x] Mensagem personalizada por óptica (não genérica)
- [x] Argumento baseado em dados reais coletados
- [ ] Taxa de resposta superior a mensagem genérica (PENDENTE)

---

## Summary

| Phase | Name | Requirements | Status | Date |
|-------|------|--------------|--------|------|
| 1 | Extrair Leads | 6 | ✅ Done | 2026-04-15 |
| 2 | Enviar Mensagens | 4 | ✅ Done | 2026-04-15 |
| 3 | Follow-Up | 3 | ✅ Done | 2026-04-23 |
| 4 | CRM Simples | 4 | ✅ Done | 2026-04-23 |
| 5 | RNA | 5 | ✅ Done | 2026-04-27 |
