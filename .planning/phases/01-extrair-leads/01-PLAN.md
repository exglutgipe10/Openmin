# PLAN.md — Phase 1: Extrair Leads

**Phase:** 1 | **Wave:** 1 | **Plans:** 1
**Requirements addressed:** PROS-01, PROS-02, PROS-03, PROS-04, PROS-05, PROS-06

---

## Plan 01 — Extrair Leads com Apify

**Objective:** Conseguir 20-30 teléfonos válidos de ópticas em BH, Uberlândia, JF via Apify Google Maps Scraper

### Tasks

#### Task 1.1 — Apify: Extrair ópticas BH

<read_first>
- `E:\AI\Antigravity\Vault\Recursos\Caixa-Rapido\WORKFLOWS\Claude_01-Pesquisa-Inteligente.json`
- `E:\AI\Antigravity\Vault\Recursos\Caixa-Rapido\ICP-Opticas-Minas-Gerais.md`
</read_first>

<action>
Usar Apify Google Maps Scraper para extrair ópticas em Belo Horizonte MG:

1. Configurar busca: "óptica Belo Horizonte MG"
2. Filtros: sem site OU site Wix/WordPress antigo OU <50 avaliaciones
3. Output fields: nome, telefone, endereço, avaliacoes, site, google_maps_url
4. Exportar para CSV temporário

Se Apify não disponível, usar método alternativo:
- Google Maps manual → buscar "ótica Belo Horizonte" → copiar 10-15 nomes + telefones
- WhatsApp Web search no número para validar
</action>

<acceptance_criteria>
- [ ] CSV com mínimo 10 ópticas em BH
- [ ] Cada linha tem: nome, telefone (válido, não XXXX), cidade
- [ ] Telefones no formato: 5531XXXXXXXX (com DDD)
</acceptance_criteria>

#### Task 1.2 — Apify: Extraer ópticas Uberlândia e JF

<read_first>
- Mesmo CSV de BH como template
</read_first>

<action>
Repetir extração para:
1. Uberlândia MG (8-10 ópticas)
2. Juiz de Fora MG (5-8 ópticas)

Mesmos filtros e output fields.
</action>

<acceptance_criteria>
- [ ] CSV com 5-8 ópticas Uberlândia
- [ ] CSV com 5-8 ópticas Juiz de Fora
- [ ] Todos telefones válidos
</acceptance_criteria>

#### Task 1.3 — Unificar e classificar por score

<read_first>
- `E:\AI\Antigravity\Vault\Recursos\Caixa-Rapido\WORKFLOW-Caixa-Rapido-v2.md` (seção FASE 1)
</read_first>

<action>
Unificar todos os CSVs em leads.csv com colunas:
- nome_otica, telefone, cidade, score_calor, argumento

Score de calor:
- Sem site: +4
- <50 avaliaciones: +3
- Redes sociais abandonadas: +3
- Sem Instagram: +2
- 100+ avaliaciones + site moderno: -3 (descartar)

Argumento baseado em: cidade + dor identificada (ex: "7 de 10 ópticas em BH não aparecem no Google")
</action>

<acceptance_criteria>
- [ ] leads.csv com 20-30 ópticas total
- [ ] Colunas: nome_otica, telefone, cidade, score_calor, argumento
- [ ] Score 0-10 para cada lead
- [ ] Headers corretos
</acceptance_criteria>

### must_haves
- leads.csv com 20-30 ópticas em BH + Uberlândia + JF
- Telefones válidos (sem XXXX)
- Score de calor classificado
- Argumento personalizado por cidade

---

## Verification

1. Ler leads.csv
2. Contar linhas (deve ter 20-30)
3. Verificar telefones com grep (não XXXX)
4. Verificar score_calor > 0
