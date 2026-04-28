---
type: source
title: "Squad CONTEÚO"
date_created: 2026-04-23
date_updated: 2026-04-23
source_count: 0
tags: [squad, conteudo, instagram, hashtags, social-media]
status: stub
---

## TL;DR

Squad CONTEÚO — líder @uma, especialidade: copy, blog, social media, e-mail. Missão: criar e distribuir conteúdo de valor que posiciona a Spartano como autoridade. Capabilities: hashtag discovery (via Instagram Intelligence Suite), engagement intelligence (comments).

## Key Claims

1. **Missão:** Criar e distribuir conteúdo de valor → posicionar Spartano como autoridade no nicho → gerar engajamento orgânico
2. **Capabilities:**
   - Hashtag Content Discovery: skill instagram-intelligence-suite (capability: Hashtags), actor `scraping_solutions/instagram-scraper-followers-following-no-cookies`, input `Account: ["#nicho"], dataToScrape: "Hashtags"`
   - Engagement Intelligence: skill instagram-intelligence-suite (capability: Comments), actor `apify/instagram-comment-scraper`, input `directUrls` de posts com alto engajamento

3. **Workflow:**
   1. @uma pesquisa hashtags do nicho
   2. Hashtag Scraper: posts com mais engajamento
   3. Comments: sentiment e temas quente
   4. Criar conteúdo basedado em insights
   5. Distribuir: posts, blog, e-mail

4. **Hashtag Strategy:**
   - Nicho: #oticas, #lentes
   - Long-tail: #oticasbh, #lentesparacarro
   - Dor: #naovejobbem, #problemasdevista
   - Tendência: #moda2026, #tendencias

5. **Outputs:** Calendário editorial baseado em hashtags, posts criados com insights de comentários, análise de sentiment

6. **Dependências:** INTELIGENCIA (@atlas) → insights de hashtags; CRIACAO (@uma) → design; MIDIA-PAGA (@morgan) → distribuição paga

## Concepts

- [[wiki/concepts/squad-conteudo|Squad Conteúdo]]
- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]
- [[wiki/concepts/hashtag-strategy|Hashtag Strategy]]

## Notes

- Leader: @uma — UX/UI + Copy
- Orquestrador: Orion / SPARTAN-COMMAND
- Ferramentas: instagram-intelligence-suite (Hashtags + Comments), Claude (@ux-design-expert) para estrutura de conteúdo