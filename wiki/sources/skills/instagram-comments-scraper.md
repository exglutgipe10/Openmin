---
type: source
title: "Instagram Comments Scraper"
date_created: 2026-04-23
date_updated: 2026-04-23
source_count: 0
tags: [skill, instagram, scraper, comments, apify, prospeccao, social-media, engagement]
status: stub
---

## TL;DR

Skill: raspa comentários de posts e reels públicos do Instagram via Apify. Actor: `apify/instagram-comment-scraper`. Custo: $0.0026/comentário. Classificação: QUENTE (pergunta sobre produto/preço), MORNO (elogio), FRIO (tag/amizade), IGNORAR (spam).

## Key Claims

1. **Actor:** `apify/instagram-comment-scraper` — oficiais Apify; 99.9% de sucesso; sem login
2. **Custo:** $0.0026/comentário (tier FREE)
3. **Input:** directUrls (URLs de posts/reels), resultsLimit (50-500.000), includeNestedComments (boolean), isNewestComments (boolean)
4. **Output:** id, text, timestamp, ownerUsername, ownerProfilePicUrl, likesCount, repliesCount
5. **Classificação de leads:**
   - QUENTE: "quanto custa", "como funciona", "onde compro"
   - MORNO: "amei", "perfeito", "já comprei"
   - FRIO: "@amiga", "😂", "🔥"
   - IGNORAR: spam, promoção, ofensivo
6. **Estratégia:** Priorizar posts com alto engajamento; 3-5 posts × 50 comentários = amostra qualificada (~$0.65)
7. **Combinações:** Followers Scraper (intersecção = alta intenção), EvolutionAPI (DM via WhatsApp), Claude (classificação)

## Budget Strategy

| Resultados | Custo Estimado |
|------------|----------------|
| 50 | ~$0.13 |
| 100 | ~$0.26 |
| 300 | ~$0.78 |
| 500 | ~$1.30 |

## Concepts

- [[wiki/concepts/instagram-comments-scraper|Instagram Comments Scraper]]
- [[wiki/concepts/apify|Apify]]
- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]

## Notes

- Como obter URL: abrir post → copiar URL `https://www.instagram.com/p/XXXXXXXX/`
- Para reels: `https://www.instagram.com/reel/XXXXXXXX/`
- Cruzamento com Followers: intersection = altíssima prioridade (segue E interage)
- classification via Claude: prompt descrito no arquivo