---
type: source
title: "Instagram Hashtag Scraper"
date_created: 2026-04-23
date_updated: 2026-04-27
source_count: 0
tags: [skill, instagram, scraper, hashtag, apify, prospeccao, social-media, discovery]
status: stub
---

## TL;DR

Skill: raspa posts e engajamento de qualquer hashtag pública do Instagram via Apify. Actor: `scraping_solutions/instagram-scraper-followers-following-no-cookies`. Custo: $0.00085/post. Usa hashtag COM # no input.

## Key Claims

1. **Actor:** `scraping_solutions/instagram-scraper-followers-following-no-cookies`; $0.00085/post; sem login; sem cookies
2. **Input:** Account (array de hashtags COM #, ex: `["#oticas"]`), resultsLimit (50-500.000), dataToScrape: "Hashtags"
3. **Output:** id, username, full_name, profile_url, caption, hashtags[], likes_count, comments_count, timestamp, is_private, is_verified
4. **Estratégia:** 100-300 posts por hashtag = amostra representativa; nichos 10k-500k posts = mais qualificado; evitar hashtags genéricas (#love, #photo)
5. **Estratégia de descoberta:**
   - Hashtag principal: #oticas (nicho geral)
   - Hashtags long-tail: #oticasbh, #oticasjf (geolocalizado)
   - Hashtags de dor: #naovejobem, #lentesparacarro (problema/solução)
   - Cruzar: posts com hashtags de dor → leads com problema real

## Budget Strategy

| Resultados | Custo Estimado |
|------------|----------------|
| 100 | ~$0.09 |
| 500 | ~$0.43 |
| 1.000 | ~$0.85 |
| 5.000 | ~$4.25 |

## Suggested Hashtags by Niche

| Nicho | Hashtags Primárias | Hashtags Long-tail |
|-------|-------------------|-------------------|
| Óticas | #oticas, #lentes, #oculos | #oticasbh, #oticasjf, #lentesparacarro |
| Gym | #academia, #fitness, #musculacao | #treinohoje, #fitnessbh |
| Restaurantes | #restaurante, #gastronomia | #comidabhbh, #restaurantejf |
| Clínicas | #clinica, #estetica, #dermatologia | #clinicabh, #esteticajf |

## Concepts

- [[wiki/concepts/instagram-hashtag-scraper|Instagram Hashtag Scraper]]
- [[wiki/concepts/apify|Apify]]
- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]

## Notes

- HASHTAG COM # no input (diferente dos outros scrapers que usam SEM @)
- Cruzar: posts com hashtag de dor → leads que têm problema real → qualificação
- Erro comum: hashtag sem # → resultado vazio