---
tags: [skill, instagram, scraper, followers, apify, prospeccao, social-media]
criado: 2026-04-23
atualizado: 2026-04-23
aliases: [instagram-followers, followers-scraper, instagram-seguidores]
triggers: [seguidores de @, quem segue, lista seguidores Instagram, seguidores Instagram @perfil, coletar seguidores]
---

# Instagram Followers Scraper

**Skill:** Raspa a lista de seguidores de qualquer perfil público do Instagram via Apify
**Gatilhos:** 'seguidores de @', 'quem segue', 'lista seguidores', 'coletar seguidores Instagram', '@perfil seguidores'

## Actor Apify

| Campo | Valor |
|-------|-------|
| **Actor ID** | `scraping_solutions/instagram-scraper-followers-following-no-cookies` |
| **Custo** | $0.00085/seguidor (tier FREE) |
| **Login requerido** | NÃO |
| **Cookies requeridos** | NÃO |

## Input

```json
{
  "Account": ["@handle_do_perfil"],
  "resultsLimit": 100,
  "dataToScrape": "Followers"
}
```

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `Account` | `string[]` | Array de usernames (SEM @, ex: `["oticasdiniz"]`) |
| `resultsLimit` | `integer` | Número de seguidores (50–500.000) |
| `dataToScrape` | `string` | Sempre `"Followers"` para esta skill |

## Output

Cada item retornado contém:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | `integer` | ID numérico do usuário no Instagram |
| `username` | `string` | Handle do perfil (@) |
| `full_name` | `string` | Nome completo |
| `profile_url` | `string` | Link direto do perfil |
| `is_private` | `boolean` | `true` se perfil é privado |
| `is_verified` | `boolean` | `true` se é verificado |

## Fluxo de Execução

```
1. Identificar perfil-alvo (concorrente, referência do nicho)
2. Validar: perfil deve ser público (username sem @ no input)
3. Chamar Apify: actor + input JSON acima
4. Executar: Apify:call-actor
5. Recuperar: Apify:get-actor-output
6. Filtrar: remover is_private: true (não acessíveis para prospecção)
7. Classificar: perfis públicos + com foto (conta ativa)
8. Apresentar: username + nome + link + flags
```

## Estratégia de Orçamento

| Resultados | Custo Estimado |
|------------|----------------|
| 100 | ~$0.09 |
| 500 | ~$0.43 |
| 1.000 | ~$0.85 |
| 5.000 | ~$4.25 |

**Recomendado PMEs:**
- 100–200 seguidores por perfil = suficiente para validar
- Múltiplos perfis com menos = melhor que 1 perfil com muitos
- Confirmar com usuário antes de rodar acima de 500 resultados

## Exemplos de Uso

### Contexto Óticas (SPARTANA)

```
Perfis-alvo: @oticasdiniz, @oticasgassi, @centrovisao
Estratégia: coletar 100 seguidores de cada = ~$0.26 total (3 perfis)
Filtro: apenas públicos com foto de perfil (conta ativa)
```

### Contexto Geral

```
Input:  { "Account": ["concorrente_x"], "resultsLimit": 200, "dataToScrape": "Followers" }
Output: 200 seguidores públicos com username, nome e link
Próximo passo: classificar por potencial → CRM ou sequência outreach
```

## Erros e Tratamento

| Erro | Causa | Solução |
|------|-------|---------|
| Resultado vazio | Username errado ou com @ | Remover @ do username |
| `is_private: true` para todos | Perfil é privado | Escolher perfil público |
| `resultsLimit` alto | Custo inesperado | Confirmar budget antes de executar |

## Combinações Recomendadas

| Combinação | Skill | Uso |
|-------------|-------|-----|
| **Cruzar dados** | `instagram-comments-scraper` | Seguidores + quem comenta = prospecção avançada |
| **Classificar** | Claude (Orion/@analyst) | Classificar perfis por potencial B2B |
| **Exportar** | CSV/CRM | Feed para sequência de outreach |

## Apify MCP Integration

```markdown
1. Apify:call-actor
   actor_id: "scraping_solutions/instagram-scraper-followers-following-no-cookies"
   input: { "Account": ["@username"], "resultsLimit": N, "dataToScrape": "Followers" }

2. Apify:get-actor-output
   (polling até status === "SUCESSO")
```

## Validação de Output

- [ ] Lista com usernames + full_name
- [ ] Links no formato `https://www.instagram.com/{username}/`
- [ ] Campo `is_private` presente para filtragem
- [ ] Contagem <= `resultsLimit` solicitado
