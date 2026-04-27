---
tags: [squad, conteudo, instagram, hashtags, social-media]
criado: 2026-04-23
atualizado: 2026-04-23
---

# Squad CONTEUDO

**Líder:** @uma
**Especialidade:** Copy, blog, social media, e-mail
**Orquestrador:** Orion / SPARTAN-COMMAND

---

## Missão

Criar e distribuir conteúdo de valor que posiciona a Spartano como autoridade no nicho e gera engajamento orgânico.

---

## Capabilities Instagram

### Hashtag Content Discovery
- **Skill:** `instagram-intelligence-suite` (capability: Hashtags)
- **Uso:** Descobrir trending topics e hashtags de nicho
- **Actor:** `scraping_solutions/instagram-scraper-followers-following-no-cookies`
- **Input:** `Account: ["#nicho"], dataToScrape: "Hashtags"`

### Engagement Intelligence
- **Skill:** `instagram-intelligence-suite` (capability: Comments)
- **Uso:** Analisar sentimento e temas dos comentários
- **Actor:** `apify/instagram-comment-scraper`
- **Input:** `directUrls` de posts com alto engajamento

---

## Responsabilidades

| Função | Ação |
|--------|------|
| **Content Discovery** | Hashtags de tendência para ideias |
| **Trend Analysis** | O que está funcionando no nicho |
| **Sentiment Analysis** | O que o público está dizendo nos comentários |
| **Content Creation** | Copy, posts, blog, newsletters |

---

## Workflow de Conteúdo

```
1. DESCUBRIR — @uma pesquisa hashtags do nicho
2. MONITORAR — Hashtag Scraper: posts com mais engajamento
3. ANALISAR — Comments: sentiment e temas quente
4. CRIAR — Content basedado em insights
5. DISTRIBUIR — Posts, blog, e-mail
```

---

## Hashtag Strategy

| Tipo | Exemplo | Uso |
|------|---------|-----|
| **Nicho** | #oticas, #lentes | Audiência específica |
| **Long-tail** | #oticasbh, #lentesparacarro | Geolocalizado/problema |
| **Dor** | #naovejobbem, #problemasdevista | Solução/serviço |
| **Tendência** | #moda2026, #tendencias | Viralidade |

---

## Outputs

- Calendário editorial baseado em hashtags
- Posts criados com base em insights de comentários
- Análise de sentiment do público

---

## Dependências

| Squad | Relação |
|-------|---------|
| **INTELIGENCIA** (@atlas) | Recebe insights de hashtags |
| **CRIACAO** (@uma) | Design e assets visuais |
| **MIDIA PAGA** (@morgan) | Distribuição paga de conteúdo |

---

## Tools & Skills

| Tool/Skill | Uso |
|------------|-----|
| `instagram-intelligence-suite` | Hashtag discovery + comments analysis |
| Claude (@ux-design-expert) | Estrutura de conteúdo |

---

*Orion orchestrator — CONTEUDO squad*
