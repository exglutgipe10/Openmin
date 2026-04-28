---
type: source
title: "Squad VENDAS"
date_created: 2026-04-23
date_updated: 2026-04-23
source_count: 0
tags: [squad, vendas, instagram, leads, prospecting]
status: stub
---

## TL;DR

Squad VENDAS — líder @victor, especialidade: prospecção, CRM, funil comercial. Missão: gerar leads qualificados, nutrir conversas, converter oportunidades em clientes. Capabilities: comments lead generation (via Apify), lead classification (QUENTE/MORNO/FRIO via Claude).

## Key Claims

1. **Missão:** Gerar leads qualificados, nutrir conversas, converter oportunidades em clientes através de prospecção outbound e inteligência de engajamento

2. **Capabilities:**
   - Comments Lead Generation: skill instagram-intelligence-suite (capability: Comments), actor `apify/instagram-comment-scraper`, input `directUrls: ["https://www.instagram.com/p/XXXXX"]`
   - Lead Classification: skill instagram-intelligence-suite (capability: Classification), critérios: QUENTE/MORNO/FRIO, input extra: texto do comentário → classificação por INTENT

3. **Workflow:**
   1. @atlas (INTELIGENCIA) identifica posts-alvo
   2. @victor executa Comments Scraper nas URLs
   3. Claude classifica: QUENTE/MORNO/FRIO
   4. @victor filtra QUENTE + MORNO
   5. CRM: username, tier, texto, source
   6. Sequência outreach (DM/WhatsApp)

4. **Classificação de Leads:**
   - QUENTE: pergunta sobre preço/produto → prioridade máxima, DM imediata
   - MORNO: elogio ou experiência positiva → nurture com conteúdo
   - FRIO: tag/amizade/emoji → nurture com valor
   - IGNORAR: spam/promoção → descartar

5. **Outputs:** Lista leads classificados por tier, CRM populado, métricas: volume, conversion rate, response rate

6. **Dependências:** INTELIGENCIA (@atlas) → posts-alvo; AUTOMACOES (@rex) → sequência nurture; INFRA (@gage) → CRM e integrações

7. **Tools:** instagram-intelligence-suite (Comments scraping + classification), EvolutionAPI (DM/WhatsApp outreach), CRM (registro e tracking), Claude (@analyst) (classificação intent)

## Concepts

- [[wiki/concepts/squad-vendas|Squad Vendas]]
- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]
- [[wiki/concepts/lead-classification|Lead Classification]]
- [[wiki/concepts/evolution-api|EvolutionAPI]]

## Notes

- Leader: @victor — SDR/Prospecção
- Orquestrador: Orion / SPARTAN-COMMAND
- Fluxo: @atlas identifica → @victor coleta → Claude classifica → CRM → DM/WhatsApp
- Prioridade: QUENTE = DM imediata, MORNO = nurture, FRIO = nurture com valor