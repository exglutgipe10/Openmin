# Requirements: Caixa-Rapido-MVP

**Defined:** 2026-04-15
**Core Value:** Vender 1-2 sites até 2026-04-20 para ópticas em MG via WhatsApp

## v1 Requirements

### Prospeção

- [x] **PROS-01**: Extrair lista de ópticas em BH via Apify Google Maps Scraper
- [x] **PROS-02**: Extrair lista de ópticas em Uberlândia via Apify
- [x] **PROS-03**: Extrair lista de ópticas em Juiz de Fora via Apify
- [x] **PROS-04**: Coletar telefones válidos das ópticas (não XXXX)
- [x] **PROS-05**: Classificar por score de calor (site? avaliações? Instagram?)
- [x] **PROS-06**: Gerar leads.csv com: nome, telefone, cidade, score, argumento

### Envio

- [x] **ENV-01**: Usar script `envios.py` existente para envio
- [x] **ENV-02**: Template mensagem v1.0: "7 de 10 ópticas não aparecem no Google"
- [x] **ENV-03**: Delay 30s entre envios (evitar blocagem)
- [x] **ENV-04**: Log todos os envios com status e message_id

### Follow-Up

- [ ] **FUP-01**: Sequência 3/7/14 dias via N8N
- [ ] **FUP-02**: Scripts prontos (Dia 3, 7, 14)
- [ ] **FUP-03**: Rastrear status: PENDING → SENT → RESPONDIDO

### CRM (Simples)

- [ ] **CRM-01**: PostgreSQL com schema definido
- [ ] **CRM-02**: Tabela envios (telefone, nome, status, message_id)
- [ ] **CRM-03**: Tabela followups (lead_id, tipo, status)
- [ ] **CRM-04**: View para acompanhar funil

## Out of Scope

| Feature | Reason |
|---------|--------|
| CRM completo | Planilha/chat suficiente para MVP |
| Outras cidades | Foco MG-3 (BH, Uberlândia, JF) |
| Outros nichos | Só ópticas por agora |
| Automação total | Script manual é suficiente |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| PROS-01 | Phase 1 | Done |
| PROS-02 | Phase 1 | Done |
| PROS-03 | Phase 1 | Done |
| PROS-04 | Phase 1 | Done |
| PROS-05 | Phase 1 | Done |
| PROS-06 | Phase 1 | Done |
| ENV-01 | Phase 2 | Done |
| ENV-02 | Phase 2 | Done |
| ENV-03 | Phase 2 | Done |
| ENV-04 | Phase 2 | Done |
| FUP-01 | Phase 3 | Pending |
| FUP-02 | Phase 3 | Pending |
| FUP-03 | Phase 3 | Pending |
| CRM-01 | Phase 4 | Pending |
| CRM-02 | Phase 4 | Pending |
| CRM-03 | Phase 4 | Pending |
| CRM-04 | Phase 4 | Pending |

**Coverage:**
- v1 requirements: 18 total
- Mapped to phases: 18
- Unmapped: 0

---
*Requirements defined: 2026-04-15*
