---
tags: [skill, instagram, scraper, intelligence, apify, prospeccao, social-media, followers, comments, hashtag]
criado: 2026-04-23
atualizado: 2026-04-23
aliases: [instagram, instagram-suite, instagram-intelligence, followers-scraper, comments-scraper, hashtag-scraper, seguidores, comentarios]
triggers: [instagram, seguidores de @, quem comenta, posts com #, coleta Instagram, prospeccao Instagram, аудинья]
---

# Instagram Intelligence Suite

**Skill:** Suite completa de raspagem do Instagram via Apify — seguidores, comentários e hashtags
**Gatilhos:** 'instagram', 'seguidores de @', 'quem comentou', 'posts com #', 'raspar Instagram', 'prospecção Instagram', 'coleta Instagram'

## Visão Geral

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
│                           │                                 │
│                    ┌──────▼──────┐                         │
│                    │   INSIGHT   │                         │
│                    │  CLASSIFY   │                         │
│                    │   EXPORT    │                         │
│                    └─────────────┘                         │
└─────────────────────────────────────────────────────────────┘
```

## Actors Disponíveis

| Capability | Actor ID | Custo | Login |
|------------|----------|-------|-------|
| **Followers** | `scraping_solutions/instagram-scraper-followers-following-no-cookies` | $0.00085/seguidor | Não |
| **Hashtags** | `scraping_solutions/instagram-scraper-followers-following-no-cookies` | $0.00085/post | Não |
| **Comments** | `apify/instagram-comment-scraper` | $0.0026/comentário | Não |

---

## CAPABILITY 1 — Followers Scraper

Raspa seguidores de qualquer perfil público.

### Input

```json
{
  "Account": ["@handle_do_perfil"],
  "resultsLimit": 100,
  "dataToScrape": "Followers"
}
```

### Output

```json
{
  "id": 123456789,
  "username": "nomeusuario",
  "full_name": "Nome Completo",
  "profile_url": "https://www.instagram.com/nomeusuario/",
  "is_private": false,
  "is_verified": false
}
```

### Quando Usar

- Mapear audiência de concorrentes
- Encontrar potenciais clientes que já seguem players do nicho
- Base para cruzamento com Comments (intersecção = alta intenção)

---

## CAPABILITY 2 — Comments Scraper

Raspa comentaristas de posts e reels públicos. **Leads de altíssima qualidade** — já demonstraram interesse ativo.

### Input

```json
{
  "directUrls": [
    "https://www.instagram.com/p/CODIGO_POST",
    "https://www.instagram.com/reel/CODIGO_REEL"
  ],
  "resultsLimit": 50,
  "includeNestedComments": false,
  "isNewestComments": false
}
```

### Como Obter a URL do Post

```
1. Abrir o post no Instagram
2. Copiar URL: https://www.instagram.com/p/XXXXXXXX/
3. Para reels: https://www.instagram.com/reel/XXXXXXXX/
```

### Output

```json
{
  "id": 789,
  "text": "Quanto custa esse óculos?",
  "timestamp": "2026-04-20T14:30:00.000Z",
  "ownerUsername": "usuario_interessado",
  "ownerProfilePicUrl": "https://...",
  "likesCount": 12,
  "repliesCount": 3
}
```

### Quando Usar

- Encontrar pessoas engajadas com posts de concorrentes
- Qualificar leads por temperatura (QUENTE/MORNO/FRIO)
- Cruzamento com Followers: intersection = altíssima prioridade

---

## CAPABILITY 3 — Hashtag Scraper

Raspa posts públicos associados a uma hashtag.

### Input

```json
{
  "Account": ["#nomeDaHashtag"],
  "resultsLimit": 100,
  "dataToScrape": "Hashtags"
}
```

### Output

```json
{
  "id": 123,
  "username": "autor_do_post",
  "full_name": "Nome Completo",
  "profile_url": "https://www.instagram.com/autor_do_post/",
  "caption": "Texto do post com hashtags...",
  "hashtags": ["#oticas", "#lentes"],
  "likes_count": 45,
  "comments_count": 8,
  "timestamp": "2026-04-20T10:00:00.000Z",
  "is_private": false,
  "is_verified": false
}
```

### Quando Usar

- Descoberta de público por tema/interesse
- Hashtags de nicho (10k–500k posts = mais qualificado)
- Mapear dores/soluções: #naovejobem, #lentesparacarro

---

## Classificação de Leads

Após coletar, aplicar classificação:

| Tier | Critério | Exemplos no texto |
|------|----------|-------------------|
| **QUENTE** | Perguntou sobre preço/produto | "quanto custa", "como funciona", "onde compro", "tem desconto" |
| **MORNO** | Elogio ou experiência positiva | "amei", "perfeito", "já comprei", "recomendo" |
| **FRIO** | Tag ou emoji | "@amiga", "😂", "🔥", "kkkk" |
| **IGNORAR** | Spam, promoção, ofensa | " DM ", "link na bio", "sigam @" |

### Prompt para Classificação

```
Classifique estes comentários em:
- QUENTE (pergunta sobre produto/preço/serviço)
- MORNO (elogio ou experiência positiva)
- FRIO (tag de amigo, emoji, irrelevante)
- IGNORAR (spam, promoção, ofensivo)

Para cada QUENTE e MORNO, extraia:
- username
- texto do comentário
- likesCount
```

---

## Cruzamento de Dados (Prospecção Avançada)

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   FOLLOWERS           COMMENTS              HASHTAGS         │
│   @concorrente       posts @concorrente     #nichomarca     │
│        │                  │                      │          │
│        └────────┬─────────┘                      │          │
│                 ▼                                │          │
│         ┌──────────────┐                         │          │
│         │ INTERSECTION │                         │          │
│         │ Segue +      │                         │          │
│         │ Comenta      │                         │          │
│         └──────────────┘                         │          │
│                 │                                │          │
│                 ▼                                ▼          │
│         ALTA PRIORIDADE              DESCOBERTA           │
│         (já conhece)                 (novo público)        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Estratégia de Cruzamento

| Metodologia | Fontes | Resultado |
|-------------|--------|-----------|
| **Alta Prioridade** | Followers ∩ Comments | Seguem E interagem = cliente potencial |
| **Descoberta** | Hashtags de nicho | Novo público qualificado |
| **Ampliação** | Followers só | Ampliar alcance |

---

## Estratégia de Orçamento

| Ação | Quantidade | Custo Estimado |
|------|------------|----------------|
| Followers | 100/perfil × 3 perfis | ~$0.26 |
| Comments | 50/post × 5 posts | ~$0.65 |
| Hashtags | 100/post × 3 hashtags | ~$0.26 |
| **Suite Completa** | — | **~$1.17** |

**Recomendado:** Múltiplos perfis/hashtags com baixa contagem > 1 perfil com alta contagem.

---

## Apify MCP — Comandos

### 1. Followers / Hashtags

```markdown
Apify:call-actor
  actor_id: "scraping_solutions/instagram-scraper-followers-following-no-cookies"
  input: {
    "Account": ["@username" | "#hashtag"],
    "resultsLimit": N,
    "dataToScrape": "Followers" | "Hashtags"
  }

Apify:get-actor-output
  (polling até status === "SUCCEEDED")
```

### 2. Comments

```markdown
Apify:call-actor
  actor_id: "apify/instagram-comment-scraper"
  input: {
    "directUrls": ["https://www.instagram.com/p/XXXXXXXX/"],
    "resultsLimit": 50,
    "includeNestedComments": false,
    "isNewestComments": false
  }

Apify:get-actor-output
  (polling até status === "SUCCEEDED")
```

---

## Exemplo Completo — Contexto Óticas

```
CONTEXTO: Prospecção para ótica em BH
OBJETIVO: Encontrar 50 leads qualificados

PASSO 1 — FOLLOWERS
  Perfil: @oticasdiniz
  resultsLimit: 100
  Custo: $0.09

PASSO 2 — COMMENTS
  URLs: 3 posts mais engajados de @oticasdiniz
  resultsLimit: 50 cada
  Custo: $0.39

PASSO 3 — CLASSIFICAR
  QUENTE: "quanto custa essa lente?", "onde compro?"
  MORNO: "já sou cliente, amei o atendimento"

PASSO 4 — CRUZAR
  intersection(followers, commenters) = alta prioridade

PASSO 5 — EXPORTAR
  CSV com: username, full_name, tier, texto
  Feed para: CRM, WhatsApp, DM
```

---

## Validação de Output

- [ ] `username` presente em todos os itens
- [ ] Links no formato `https://www.instagram.com/{username}/`
- [ ] Sem dados pessoais sensíveis (o actor não expõe)
- [ ] Contagem <= `resultsLimit` solicitado
- [ ] Erro = post privado ou URL inválida (não retry automático)

## Limitações Conhecidas

| Limitação | Impacto | Solução |
|-----------|---------|---------|
| Perfil privado | Followers/Hashtags retorna vazio | Escolher perfil público |
| Post privado | Comments retorna erro | Pedir URL pública |
| Rate limits | Execução muito rápida | Adicionar delay entre chamadas |
| Comentários aninhados | `includeNestedComments: true` = custo 2x | Ativar só se necessário |

## Combinações com Outras Skills

| Skill | Integração |
|-------|-----------|
| `evolution-api` | DM personalizada via WhatsApp para leads QUENTE |
| CRM/CSV | Exportar para planilha ou sistema de tracking |
| Claude (@analyst) | Classificação + qualificação de leads |

---

_Parte da Instagram Intelligence Suite — Apify + AIOX God Mode_
