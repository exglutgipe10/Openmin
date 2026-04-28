---
type: source
title: "Squad INTELIGENCIA"
date_created: 2026-04-23
date_updated: 2026-04-23
source_count: 0
tags: [squad, inteligencia, instagram, competitive-intelligence]
status: stub
---

## TL;DR

Squad INTELIGENCIA — líder @atlas, especialidade: pesquisa, tendências, inteligência competitiva. Missão: mapear ambiente competitivo, identificar oportunidades, gerar inteligência acionável. Capabilities: followers intelligence + hashtag intelligence via Instagram Intelligence Suite.

## Key Claims

1. **Missão:** Mapear ambiente competitivo, identificar oportunidades de mercado, gerar inteligência acionável para os outros squads

2. **Capabilities:**
   - Followers Intelligence: skill instagram-intelligence-suite (capability: Followers), actor `scraping_solutions/instagram-scraper-followers-following-no-cookies`, input `Account: ["@concorrente"], dataToScrape: "Followers"`
   - Hashtag Intelligence: skill instagram-intelligence-suite (capability: Hashtags), actor `scraping_solutions/instagram-scraper-followers-following-no-cookies`, input `Account: ["#nicho"], dataToScrape: "Hashtags"`

3. **Workflow:**
   1. @atlas seleciona perfis/hashtags-alvo
   2. Instagram Intelligence Suite (Followers/Hashtags)
   3. Cruzamento de dados + classificação
   4. Reporta insights para squads dependentes (VENDAS, CONTEUDO, MIDIA-PAGA)

4. **Outputs:** Relatório audiência concorrentes (quantidade, perfil, engajamento), mapa hashtags do nicho (volume, competição), lista leads via hashtag (público novo), cruzamento: intersection com VENDAS (leads alta prioridade)

5. **Dependências:** VENDAS → recebe leads qualificados; CONTEUDO → recebe hashtags tendência; MIDIA-PAGA → recebe audiência para targeting

6. **Tools:** instagram-intelligence-suite (Followers + Hashtags scraping), WebSearch (pesquisa complementar), Claude (@analyst) (análise e síntese)

## Concepts

- [[wiki/concepts/squad-inteligencia|Squad Inteligencia]]
- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]
- [[wiki/concepts/competitive-intelligence|Competitive Intelligence]]

## Notes

- Leader: @atlas — Analista de Negócios
- Orquestrador: Orion / SPARTAN-COMMAND
- Fluxo: @atlas coleta → classifica → reporta para @victor (VENDAS), @uma (CONTEUDO), @morgan (MIDIA-PAGA)