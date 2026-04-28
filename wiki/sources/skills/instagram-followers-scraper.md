---
type: source
title: "Instagram Followers Scraper"
date_created: 2026-04-23
date_updated: 2026-04-23
source_count: 0
tags: [skill, instagram, scraper, followers, apify, prospeccao, social-media]
status: stub
---

## TL;DR

Skill: raspa lista de seguidores de qualquer perfil público do Instagram via Apify. Actor: `scraping_solutions/instagram-scraper-followers-following-no-cookies`. Custo: $0.00085/seguidor. Sem login, sem cookies.

## Key Claims

1. **Actor:** `scraping_solutions/instagram-scraper-followers-following-no-cookies`; custo $0.00085/seguidor; sem login; sem cookies
2. **Input:** Account (array de usernames SEM @), resultsLimit (50-500.000), dataToScrape: "Followers"
3. **Output:** id, username, full_name, profile_url, is_private, is_verified
4. **Estratégia:** 100-200 seguidores por perfil = suficiente para validar; múltiplos perfis com menos = melhor que 1 com muitos; confirmar budget acima de 500
5. **Contexto Óticas:** Perfis-alvo: @oticasdiniz, @oticasgassi, @centrovisao; coletar 100 de cada = ~$0.26 total; filtro: apenas públicos com foto

## Budget Strategy

| Resultados | Custo Estimado |
|------------|----------------|
| 100 | ~$0.09 |
| 500 | ~$0.43 |
| 1.000 | ~$0.85 |
| 5.000 | ~$4.25 |

## Concepts

- [[wiki/concepts/instagram-followers-scraper|Instagram Followers Scraper]]
- [[wiki/concepts/apify|Apify]]
- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]

## Notes

- Username SEM @ no input (ex: `["oticasdiniz"]` não `["@oticasdiniz"]`)
- Filtrar: remover is_private: true (não acessíveis para prospecção)
- Próximo passo: classificar por potencial → CRM ou sequência outreach
- Combinação recomendada: Comments Scraper para prospecção avançada (cruzar dados)