---
tags: [skill, instagram, scraper, comments, apify, prospeccao, social-media, engagement]
criado: 2026-04-23
atualizado: 2026-04-23
aliases: [instagram-comments, comments-scraper, comentarios-instagram, quem-comenta]
triggers: [comentarios de @, quem comenta, lista comentarios, engajamento Instagram, comantaristas, post Instagram, reel]
---

# Instagram Comments Scraper

**Skill:** Raspa comentários de posts e reels públicos do Instagram via Apify
**Gatilhos:** 'comentarios de @', 'quem comenta', 'lista comentarios', 'engajamento Instagram', 'comentaristas', 'post Instagram', 'reel'

## Actor Apify

| Campo | Valor |
|-------|-------|
| **Actor ID** | `apify/instagram-comment-scraper` |
| **Desenvolvido por** | Apify (oficial) |
| **Custo** | $0.0026/comentário (tier FREE) |
| **Confiabilidade** | 99,9% de sucesso |
| **Login requerido** | NÃO |

## Input

```json
{
  "directUrls": [
    "https://www.instagram.com/p/CODIGO_DO_POST",
    "https://www.instagram.com/reel/CODIGO_DO_REEL"
  ],
  "resultsLimit": 50,
  "includeNestedComments": false,
  "isNewestComments": false
}
```

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `directUrls` | `string[]` | URLs completas de posts ou reels |
| `resultsLimit` | `integer` | Comentários por URL (50–500.000) |
| `includeNestedComments` | `boolean` | `true` = incluir respostas (custo adicional) |
| `isNewestComments` | `boolean` | `true` = mais recentes primeiro (custo adicional) |

## Como Obter a URL do Post/Reel

```
1. Abrir o post no Instagram (desktop ou app)
2. Copiar a URL: https://www.instagram.com/p/XXXXXXXX/
3. Para reels: https://www.instagram.com/reel/XXXXXXXX/
```

## Output

Cada item retornado contém:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | `integer` | ID único do comentário |
| `text` | `string` | Texto do comentário |
| `timestamp` | `string` | Data/hora do comentário |
| `ownerUsername` | `string` | Handle de quem comentou (@) |
| `ownerProfilePicUrl` | `string` | URL da foto de perfil |
| `likesCount` | `integer` | Curtidas no comentário |
| `repliesCount` | `integer` | Número de respostas |

## Fluxo de Execução

```
1. Identificar post/reel-alvo (concorrente, referência do nicho)
2. Obter URL pública do post: https://www.instagram.com/p/XXXXXXXX/
3. Validar: post deve ser público (não privado)
4. Chamar Apify: actor + input JSON acima
5. Executar: Apify:call-actor
6. Recuperar: Apify:get-actor-output
7. Filtrar: remover spam, bots, comentários vazios
8. Classificar: por engajamento (likesCount + repliesCount)
9. Extrair: lista única de ownerUsername
```

## Classificação de Leads por Comentário

| Tier | Característica | Sinal |
|------|---------------|-------|
| **QUENTE** | Perguntou sobre preço/produto | "quanto custa", "como funciona", "onde compro" |
| **MORNO** | Elogio ou experiência positiva | "amei", "perfeito", "já comprei" |
| **FRIO** | Tag de amigo ou emoji | "@amiga", "😂", "🔥" |
| **IGNORAR** | Spam, "@" em série, irrelevante | promoção, link,ofensivo |

## Estratégia de Orçamento

| Resultados | Custo Estimado |
|------------|----------------|
| 50 | ~$0.13 |
| 100 | ~$0.26 |
| 300 | ~$0.78 |
| 500 | ~$1.30 |

**Recomendado PMEs:**
- Priorizar posts com alto engajamento (mais comentários reais por $)
- 3–5 posts × 50 comentários = amostra qualificada (~$0.65)
- Focar em posts de promoções, lançamentos, depoimentos

## Exemplos de Uso

### Contexto Óticas (SPARTANA)

```
1. Encontrar posts de @oticasdiniz com mais engajamento
2. Copiar URLs dos 3 posts mais commentados
3. Rodar: resultsLimit: 50 por post
4. Extrair usernames únicos dos commenteristas
5. Classificar: QUENTE/MORNO/FRIO
6. Leads QUENTE + MORNO = prospecção prioritária
```

### Cruzamento com Followers

```
Followers Scraper → seguidores do concorrente
Comments Scraper → quem interage com posts do concorrente
Intersecção → segue E interage = altíssima intenção
```

## Erros e Tratamento

| Erro | Causa | Solução |
|------|-------|---------|
| Actor retorna erro | Post privado ou URL inválida | Pedir nova URL pública |
| resultsLimit > disponíveis | Post tem menos comentários | Actor retorna todos (sem erro) |
| Comentários em branco | Spam ou erro do actor | Filtrar `text` vazio no pós-processamento |

## Combinações Recomendadas

| Combinação | Skill | Uso |
|------------|-------|-----|
| **Cruzar Followers** | `instagram-followers-scraper` | Seguidores ∩ Comentadores = alta intenção |
| **Classificar** | Claude (Orion/@analyst) | Classificar QUENTE/MORNO/FRIO |
| **Exportar** | CSV/CRM | Feed para sequência outreach |
| **Enriquecer** | EvolutionAPI | DM personalizada via WhatsApp |

## Apify MCP Integration

```markdown
1. Apify:call-actor
   actor_id: "apify/instagram-comment-scraper"
   input: {
     "directUrls": ["https://www.instagram.com/p/XXXXXXXX/"],
     "resultsLimit": 50,
     "includeNestedComments": false,
     "isNewestComments": false
   }

2. Apify:get-actor-output
   (polling até status === "SUCESSO")
```

## Validação de Output

- [ ] Lista com `ownerUsername` + `text` + `likesCount`
- [ ] Links no formato `https://www.instagram.com/{username}/`
- [ ] Campo `timestamp` para ordenação
- [ ] Campo `repliesCount` para identificar conversas
- [ ] Contagem <= `resultsLimit` solicitado

## Prompt para Classificação Claude

```
Classifique estes comentários em:
- QUENTE (pergunta sobre produto/preço/serviço)
- MORNO (elogio ou experiência positiva)
- FRIO (tag de amigo, emoji, irrelevante)
- IGNORAR (spam, promoção, ofensivo)

Extraia os usernames dos leads QUENTE e MORNO com seu texto.
```
