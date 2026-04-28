---
type: concept
title: "Apify"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 5
tags: [apify, scraper, web-scraping, automation, platform, instagram]
status: stable
---

# Apify

Plataforma de web scraping e automação de navegador que executa actors — scripts prontos para coletar dados de qualquer site. No contexto Spartano, é a infraestrutura por trás da [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]].

## Key Concepts

### O que é um Actor

Um **Actor** no Apify é um script executável que pode scrapear qualquer website ou realizar automação de navegador. Actors são stateless (não mantêm estado entre execuções) e cobrados por unidade de dado coletado. São.versionados, documentados e podem ser combinados em pipelines.

### Actors utilizados pela Spartano

| Actor | Uso | Custo |
|---|---|---|
| `scraping_solutions/instagram-scraper-followers-following-no-cookies` | Followers + Hashtags do Instagram | $0.00085/unit |
| `apify/instagram-comment-scraper` | Comentários de posts/reels | $0.0026/comentário |

### Modelo de Preços

- **Custo por unidade** — cobrado por dado coletado (seguidor, comentário, post)
- **Tier FREE** — inclui créditos gratuitos suficientes para testes iniciais (~50 comments ou ~100 followers)
- **Escala** — quanto menor o volume por perfil/hashtag, melhor o custo-benefício (múltiplos perfis com baixa contagem > 1 perfil com alta contagem)

### Limitações Conhecidas

- **Perfil privado** → Followers/Hashtags retornam vazio
- **Post privado** → Comments retorna erro
- **Hashtag SEM #** → resultado vazio (erro comum)
- **Username COM @** → resultado vazio (deve-se usar SEM @)

### Plataforma vs. Código Próprio

| | Apify Actors | Código próprio |
|---|---|---|
| Tempo de setup | Minutos | Dias/semanas |
| Manutenção | Apify cuida | Mão própria |
| Escalabilidade | Incluída |需 resolver |
| Custo inicial | $0 | Alto (dev time) |
| Confiabilidade | 99.9% (oficial) | Variável |

## Framework / Method

**Pipeline de Dados via Apify:**

```
Input (username/hashtag/post URL)
    │
    ▼
┌─────────────────────────┐
│  Apify Actor (scraper)  │  ← executa no cloud
└────────────┬────────────┘
             │ JSON/CSV output
             ▼
     ┌───────────────┐
     │  Claude ou    │  ← classificação / qualificação
     │  análise      │
     └───────┬───────┘
             │
             ▼
     ┌───────────────┐
     │  CRM / DM     │  ← ação comercial
     └───────────────┘
```

## Related Concepts

- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]] — suite que usa Apify actors
- [[wiki/concepts/instagram-followers-scraper|Instagram Followers Scraper]] — actor para followers
- [[wiki/concepts/instagram-comments-scraper|Instagram Comments Scraper]] — actor para comments
- [[wiki/concepts/instagram-hashtag-scraper|Instagram Hashtag Scraper]] — actor para hashtags
- [[wiki/concepts/evolution-api|EvolutionAPI]] — complementa o stack com entrega de DM

## Related Sources

- [[wiki/sources/skills/instagram-intelligence-suite|Instagram Intelligence Suite (skill source)]]
- [[wiki/sources/skills/instagram-followers-scraper|Instagram Followers Scraper]]
- [[wiki/sources/skills/instagram-comments-scraper|Instagram Comments Scraper]]
- [[wiki/sources/skills/instagram-hashtag-scraper|Instagram Hashtag Scraper]]
- [[wiki/sources/squads/squad-inteligencia|Squad Inteligencia]]
