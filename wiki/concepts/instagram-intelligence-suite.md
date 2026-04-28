---
type: concept
title: "Instagram Intelligence Suite"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 10
tags: [skill, instagram, scraper, apify, intelligence, prospeccao, social-media, followers, comments, hashtag]
status: stable
---

# Instagram Intelligence Suite

Suite de raspagem de dados do Instagram via [[wiki/concepts/apify|Apify]] — 3 capabilities que geram inteligência acionável para prospecção, conteúdo e mídia paga. Cada capability gera um tipo de dado que, cruzado com os outros, produz leads de alta qualidade.

## Key Concepts

### 3 Capabilities

| Capability | Actor Apify | Custo | Input | Output-chave |
|---|---|---|---|---|
| **Followers** | `scraping_solutions/instagram-scraper-followers-following-no-cookies` | $0.00085/seguidor | `Account: ["username"]` (SEM @) | username, full_name, profile_url, is_private |
| **Hashtags** | mesmo actor com `dataToScrape: "Hashtags"` | $0.00085/post | `Account: ["#hashtag"]` (COM #) | username, caption, hashtags[], likes_count, comments_count |
| **Comments** | `apify/instagram-comment-scraper` | $0.0026/comentário | `directUrls: ["URL-do-post"]` | username, text, timestamp, likesCount, repliesCount |

### Classificação de Leads

Após coletar comments, cada comentário é classificado por intenção:

- **QUENTE** — pergunta sobre preço/produto/serviço (`"quanto custa"`, `"onde compro"`) → prioridade máxima, DM imediata
- **MORNO** — elogio ou experiência positiva (`"amei"`, `"perfeito"`, `"já comprei"`) → nurture com conteúdo
- **FRIO** — tag, amizade ou emoji (`"@amiga"`, `"😂"`, `"🔥"`) → nurture com valor
- **IGNORAR** — spam ou promoção (`"DM"`, `"link na bio"`) → descartar

### Cruzamento de Dados

O poder da suite está no cruzamento entre capabilities:

- **Alta Prioridade** = Followers ∩ Comments (pessoa que segue E interage = cliente potencial quente)
- **Descoberta** = Hashtags de nicho (público novo via posts engajados)
- **Ampliação** = Followers apenas (alcance扩大到 Audience)

### Orçamento da Suite Completa

| Capability | Volume | Custo |
|---|---|---|
| Followers | 100 × 3 perfis | ~$0.26 |
| Comments | 50 × 5 posts | ~$0.65 |
| Hashtags | 100 × 3 hashtags | ~$0.26 |
| **Total** | | **~$1.17** |

### Arquitetura

```
┌──────────────────────────────────────────────────────────────┐
│              INSTAGRAM INTELLIGENCE SUITE                     │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │  FOLLOWERS   │  │   COMMENTS   │  │   HASHTAGS   │       │
│  │  @username   │  │   post URL   │  │   #hashtag   │       │
│  │  $0.00085/sc │  │  $0.0026/c   │  │  $0.00085/p  │       │
│  └──────────────┘  └──────────────┘  └──────────────┘       │
│          │                │                │                 │
│          └────────────────┼────────────────┘                 │
│                           ▼                                  │
│                   ┌───────▼───────┐                          │
│                   │    INSIGHT    │                          │
│                   │   CLASSIFY    │                          │
│                   │    EXPORT     │                          │
│                   └───────────────┘                          │
└──────────────────────────────────────────────────────────────┘
```

## Framework / Method

**Workflow completo (Squad INTELIGENCIA → VENDAS):**
1. [[wiki/concepts/squad-inteligencia|@atlas]] seleciona perfis/hashtags-alvo
2. Executa Followers + Hashtags scraping
3. Squad VENDAS executa Comments scraping nos posts-alvo
4. Claude classifica comentários: QUENTE/MORNO/FRIO
5. Cruzamento intersection(followers, commenters) = alta prioridade
6. Exportação CSV → CRM/WhatsApp/DM

## Related Concepts

- [[wiki/concepts/apify|Apify]] — plataforma que executa todos os actors
- [[wiki/concepts/instagram-followers-scraper|Instagram Followers Scraper]] — capability de followers
- [[wiki/concepts/instagram-comments-scraper|Instagram Comments Scraper]] — capability de comments
- [[wiki/concepts/instagram-hashtag-scraper|Instagram Hashtag Scraper]] — capability de hashtags
- [[wiki/concepts/squad-inteligencia|Squad Inteligencia]] — consumidor primário (Followers + Hashtags)
- [[wiki/concepts/squad-vendas|Squad Vendas]] — lead classification e outreach
- [[wiki/concepts/squad-conteudo|Squad Conteúdo]] — usa Hashtags para descoberta de conteúdo
- [[wiki/concepts/evolution-api|EvolutionAPI]] — entrega DM via WhatsApp
- [[wiki/concepts/crm|CRM]] — destino dos dados exportados
- [[wiki/concepts/lead-classification|Lead Classification]] — critério QUENTE/MORNO/FRIO

## Related Sources

- [[wiki/sources/skills/instagram-intelligence-suite|Instagram Intelligence Suite (skill source)]]
- [[wiki/sources/skills/instagram-followers-scraper|Instagram Followers Scraper]]
- [[wiki/sources/skills/instagram-comments-scraper|Instagram Comments Scraper]]
- [[wiki/sources/skills/instagram-hashtag-scraper|Instagram Hashtag Scraper]]
- [[wiki/sources/squads/squad-inteligencia|Squad Inteligencia]]
- [[wiki/sources/squads/squad-vendas|Squad Vendas]]
- [[wiki/sources/squads/squad-conteudo|Squad Conteúdo]]
- [[wiki/sources/agencia-spartana/portfolio-servicos-oticas|Portfolio Óticas]]
- [[wiki/sources/anotacoes/mentoria-aumento-audiencia-instagram|Mentoria Audiência Instagram]]
