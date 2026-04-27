---
tags: [skill, instagram, scraper, hashtag, apify, prospeccao, social-media, discovery]
criado: 2026-04-23
atualizado: 2026-04-23
aliases: [instagram-hashtag, hashtag-scraper, hashtag-instagram, posts com #]
Tags: [hashtag, posts com #, conteudo por hashtag, descobrir posts Instagram, explorar hashtag]
---

# Instagram Hashtag Scraper

**Skill:** Raspa posts e engajamento de qualquer hashtag pública do Instagram via Apify
**Gatilhos:** 'hashtag', 'posts com #', 'descobrir por hashtag', 'explorar #', 'conteudo hashtag'

## Actor Apify

| Campo | Valor |
|-------|-------|
| **Actor ID** | `scraping_solutions/instagram-scraper-followers-following-no-cookies` |
| **Custo** | $0.00085/post (tier FREE) |
| **Login requerido** | NÃO |
| **Cookies requeridos** | NÃO |

## Input

```json
{
  "Account": ["#nomeDaHashtag"],
  "resultsLimit": 100,
  "dataToScrape": "Hashtags"
}
```

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `Account` | `string[]` | Array de hashtags (COM #, ex: `["#oticas", "#marketingdigital"]`) |
| `resultsLimit` | `integer` | Número de posts (50–500.000) |
| `dataToScrape` | `string` | Sempre `"Hashtags"` para esta skill |

## Output

Cada item retornado contém:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | `integer` | ID do post |
| `username` | `string` | Handle do autor (@) |
| `full_name` | `string` | Nome completo do autor |
| `profile_url` | `string` | Link direto do perfil |
| `caption` | `string` | Texto da legenda do post |
| `hashtags` | `string[]` | Todas as hashtags do post |
| `likes_count` | `integer` | Número de likes |
| `comments_count` | `integer` | Número de comentários |
| `timestamp` | `string` | Data/hora do post |
| `is_private` | `boolean` | `true` se perfil do autor é privado |
| `is_verified` | `boolean` | `true` se autor é verificado |

## Fluxo de Execução

```
1. Identificar hashtag-alvo (nicho, tendência, tema)
2. Validar: hashtag com # no input
3. Chamar Apify: actor + input JSON acima
4. Executar: Apify:call-actor
5. Recuperar: Apify:get-actor-output
6. Filtrar: remover autores privados + posts spam
7. Classificar: por likes_count + comments_count (engajamento)
8. Apresentar: username + caption + hashtags + engajamento
```

## Estratégia de Orçamento

| Resultados | Custo Estimado |
|------------|----------------|
| 100 | ~$0.09 |
| 500 | ~$0.43 |
| 1.000 | ~$0.85 |
| 5.000 | ~$4.25 |

**Recomendado PMEs:**
- 100–300 posts por hashtag = amostra representativa
- Hashtags de nicho (10k–500k posts) = público mais qualificado
- Evitar hashtags genéricas (#love, #photo) = muito spam
- Confirmar com usuário antes de rodar acima de 500 resultados

## Exemplos de Uso

### Contexto Óticas (SPARTANA)

```
Hashtags-alvo: #oticas, #lentes, #oculos, #visao, #lentesdecontato
Estratégia: posts com hashtags de nicho = público-alvo qualificado
Filtrar: posts de perfis públicos com foto + nome completo
```

### Estratégia de Descoberta

```
1. Hashtag principal: #oticas (nicho geral)
2. Hashtags long-tail: #oticasbh, #oticasjf (geolocalizado)
3. Hashtags de dor: #naovejobem, #lentesparacarro (problema/solução)
4. Cruzar: posts com hashtags de dor → leads com problema real
```

## Erros e Tratamento

| Erro | Causa | Solução |
|------|-------|---------|
| Resultado vazio | Hashtag inexistente ou com erro | Verificar grafia (com #) |
| Muitos resultados spam | Hashtag muito genérica | Trocar por hashtag de nicho |
| Todos autores privados | Posts de perfis privados | Hashtag pública garante posts visíveis, mas autores podem ser privados |

## Combinações Recomendadas

| Combinação | Skill | Uso |
|------------|-------|-----|
| **Cruzar Followers** | `instagram-followers-scraper` | Quem posta com hashtag + seguidores do concorrente |
| **Cruzar Comments** | `instagram-comments-scraper` | Quem comenta em posts com hashtag = alta intenção |
| **Análise de nicho** | Claude (Orion/@analyst) | Mapear hashtags de dor, competitors, geo |
| **Enriquecimento** | EvolutionAPI / CRM | Perfis qualificados → sequência outreach |

## Apify MCP Integration

```markdown
1. Apify:call-actor
   actor_id: "scraping_solutions/instagram-scraper-followers-following-no-cookies"
   input: { "Account": ["#hashtag"], "resultsLimit": N, "dataToScrape": "Hashtags" }

2. Apify:get-actor-output
   (polling até status === "SUCESSO")
```

## Hashtags Sugeridas por Nicho

| Nicho | Hashtags Primárias | Hashtags Long-tail |
|-------|-------------------|-------------------|
| Óticas | #oticas, #lentes, #oculos | #oticasbh, #oticasjf, #lentesparacarro |
| Gym | #academia, #fitness, #musculacao | #treinohoje, #fitnessbh |
| Restaurantes | #restaurante, #gastronomia | #comidabhbh, #restaurantejf |
| Clínicas | #clinica, #estetica, #dermatologia | #clinicabh, #esteticajf |

## Validação de Output

- [ ] Lista com usernames + caption + hashtags
- [ ] Campo `likes_count` e `comments_count` para rank
- [ ] Links no formato `https://www.instagram.com/{username}/`
- [ ] Campo `is_private` presente para filtragem
- [ ] Lista de `hashtags` no post para cruzamento
