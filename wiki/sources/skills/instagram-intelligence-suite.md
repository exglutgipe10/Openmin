---
type: source
title: "Instagram Intelligence Suite"
date_created: 2026-04-23
date_updated: 2026-04-23
source_count: 0
tags: [skill, instagram, scraper, intelligence, apify, prospeccao, social-media, followers, comments, hashtag]
status: stub
---

## TL;DR

Suite completa de raspagem do Instagram via Apify — 3 capabilities: Followers ($0.00085/sc), Comments ($0.0026/c), Hashtags ($0.00085/post). Cruzamento de dados: Followers ∩ Comments = alta prioridade. Contexto: prospecção para óticas em BH (exemplo completo).

## Key Claims

1. **3 Actors:**
   - Followers: `scraping_solutions/instagram-scraper-followers-following-no-cookies` — $0.00085/seguidor
   - Hashtags: mesmo actor com dataToScrape: "Hashtags" — $0.00085/post
   - Comments: `apify/instagram-comment-scraper` — $0.0026/comentário

2. **Classificação de Leads:**
   - QUENTE: pergunta sobre preço/produto/serviço ("quanto custa", "onde compro")
   - MORNO: elogio ou experiência positiva ("amei", "perfeito", "já comprei")
   - FRIO: tag/amizade/emoji ("@amiga", "😂", "🔥")
   - IGNORAR: spam/promoção ("DM", "link na bio")

3. **Cruzamento de Dados:**
   - Alta Prioridade: Followers ∩ Comments (segue E interage = cliente potencial)
   - Descoberta: Hashtags de nicho (novo público)
   - Ampliação: Followers só (alcance)

4. **Orçamento suite completa:**
   - Followers: 100/perfil × 3 perfis = ~$0.26
   - Comments: 50/post × 5 posts = ~$0.65
   - Hashtags: 100/post × 3 hashtags = ~$0.26
   - Total suite: ~$1.17

5. **Exemplo Óticas (completo):**
   - CONTEXTO: Prospecção para ótica em BH, objetivo 50 leads qualificados
   - PASSO 1: Followers @oticasdiniz, 100 resultados, $0.09
   - PASSO 2: Comments 3 posts mais engajados, 50 cada, $0.39
   - PASSO 3: Classificar QUENTE/MORNO
   - PASSO 4: Cruzamento intersection(followers, commenters)
   - PASSO 5: Exportar CSV → CRM/WhatsApp/DM

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│           INSTAGRAM INTELLIGENCE SUITE                      │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │  FOLLOWERS   │  │   COMMENTS   │  │   HASHTAGS   │    │
│  │  @username   │  │  post URL    │  │   #hashtag   │    │
│  │  $0.00085/sc │  │  $0.0026/c   │  │  $0.00085/p  │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│          │                │                │                │
│          └────────────────┼────────────────┘                │
│                           ▼                                 │
│                    ┌──────▼──────┐                         │
│                    │   INSIGHT   │                         │
│                    │  CLASSIFY   │                         │
│                    │   EXPORT    │                         │
│                    └─────────────┘                         │
└─────────────────────────────────────────────────────────────┘
```

## Concepts

- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]
- [[wiki/concepts/apify|Apify]]
- [[wiki/concepts/instagram-followers-scraper|Instagram Followers Scraper]]
- [[wiki/concepts/instagram-comments-scraper|Instagram Comments Scraper]]
- [[wiki/concepts/instagram-hashtag-scraper|Instagram Hashtag Scraper]]

## Notes

- Múltiplos perfis/hashtags com baixa contagem > 1 perfil/hashtag com alta contagem (custo-benefício)
- Limitações: perfil privado = Followers/Hashtags retorna vazio; post privado = Comments retorna erro
- Combinações: EvolutionAPI (DM via WhatsApp), CRM/CSV (export), Claude (classificação + qualificação)