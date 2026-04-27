---
tags: [squad, inteligencia, instagram, competitive-intelligence]
criado: 2026-04-23
atualizado: 2026-04-23
---

# Squad INTELIGENCIA

**Líder:** @atlas
**Especialidade:** Pesquisa, tendências, inteligência competitiva
**Orquestrador:** Orion / SPARTAN-COMMAND

---

## Missão

Mapear o ambiente competitivo, identificar oportunidades de mercado e gerar inteligência acionável para os outros squads.

---

## Capabilities Instagram

### Followers Intelligence
- **Skill:** `instagram-intelligence-suite` (capability: Followers)
- **Uso:** Mapear audiência de concorrentes
- **Actor:** `scraping_solutions/instagram-scraper-followers-following-no-cookies`
- **Input:** `Account: ["@concorrente"], dataToScrape: "Followers"`

### Hashtag Intelligence
- **Skill:** `instagram-intelligence-suite` (capability: Hashtags)
- **Uso:** Descobrir públicos por tema, mapear hashtags de nicho
- **Actor:** `scraping_solutions/instagram-scraper-followers-following-no-cookies`
- **Input:** `Account: ["#nicho"], dataToScrape: "Hashtags"`

---

## Responsabilidades

| Função | Ação |
|--------|------|
| **Competitive Intelligence** | Monitorar seguidores de concorrentes |
| **Market Research** | Hashtags de nicho para identificar tendências |
| **Audience Mapping** | Cruzamento de audiências (Followers ∩ Comments) |
| **Gap Analysis** | Identificar lacunas não atendidas pelo mercado |

---

## Workflow de Inteligência

```
1. IDENTIFICAR — @atlas seleciona perfis/hashtags-alvo
2. COLETAR — Instagram Intelligence Suite (Followers/Hashtags)
3. ANALISAR — Cruzamento de dados + classificação
4. REPORTAR — Insights para squads dependentes (VENDAS, CONTEUDO, MIDIA PAGA)
```

---

## Outputs

- Relatório de audiência de concorrentes (quantidade, perfil, engajamento)
- Mapa de hashtags do nicho com volume e competição
- Lista de leads descobertos via hashtag (público novo)
- Cruzamento: intersection com VENDAS (leads de alta prioridade)

---

## Dependências

| Squad | Relação |
|-------|---------|
| **VENDAS** | Recebe leads qualificados de @atlas |
| **CONTEUDO** | Recebe hashtags de tendência |
| **MIDIA PAGA** | Recebe audiência para targeting |

---

## Tools & Skills

| Tool/Skill | Uso |
|------------|-----|
| `instagram-intelligence-suite` | Followers + Hashtags scraping |
| WebSearch | Pesquisa de mercado complementar |
| Claude (@analyst) | Análise e síntese de dados |

---

*Orion orchestrator — INTELIGENCIA squad*
