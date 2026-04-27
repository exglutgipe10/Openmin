---
tags: [squad, vendas, instagram, leads, prospecting]
criado: 2026-04-23
atualizado: 2026-04-23
---

# Squad VENDAS

**Líder:** @victor
**Especialidade:** Prospecção, CRM, funil comercial
**Orquestrador:** Orion / SPARTAN-COMMAND

---

## Missão

Gerar leads qualificados, nutrir conversas e converter oportunidades em clientes através de prospecção outbound e inteligência de engajamento.

---

## Capabilities Instagram

### Comments Lead Generation
- **Skill:** `instagram-intelligence-suite` (capability: Comments)
- **Uso:** Extrair comentaristas de posts como leads de alta qualidade
- **Actor:** `apify/instagram-comment-scraper`
- **Input:** `directUrls: ["https://www.instagram.com/p/XXXXX"]`

### Lead Classification
- **Skill:** `instagram-intelligence-suite` (capability: Classification)
- **Critérios:** QUENTE / MORNO / FRIO
- **Input extra:** texto do comentário → classificação por INTENT

---

## Responsabilidades

| Função | Ação |
|--------|------|
| **Lead Generation** | Extrair commenters como leads |
| **Lead Qualification** | Classificar por temperatura (QUENTE/MORNO/FRIO) |
| **CRM Integration** | Registrar leads classificados |
| **Outreach** | Sequência de abordagem (DM/WhatsApp) |

---

## Workflow de Vendas

```
1. COLETAR — @atlas (INTELIGENCIA) identifica posts-alvo
2. RASPAR — @victor executa Comments Scraper nas URLs
3. CLASSIFICAR — Claude classifica: QUENTE/MORNO/FRIO
4. QUALIFICAR — @victor filtra QUENTE + MORNO
5. REGISTRAR — CRM: username, tier, texto, source
6. ABORDAR — Sequência outreach (DM/WhatsApp)
```

---

## Classificação de Leads

| Tier | Sinal | Ação |
|------|-------|------|
| **QUENTE** | Pergunta sobre preço/produto | Prioridade máxima, DM imediata |
| **MORNO** | Elogio ou experiência positiva | Nurture com conteúdo |
| **FRIO** | Tag/amizade/emoji | Nutrir com valor |
| **IGNORAR** | Spam/promoção | Descartar |

---

## Outputs

- Lista de leads classificados por tier
- CRM populado com leads qualificados
- Métricas: volume, conversion rate, response rate

---

## Dependências

| Squad | Relação |
|-------|---------|
| **INTELIGENCIA** (@atlas) | Fornece posts-alvo para raspar |
| **AUTOMACOES** (@rex) | Executa sequência de nurture |
| **INFRA** (@gage) | Mantém CRM e integrações |

---

## Tools & Skills

| Tool/Skill | Uso |
|------------|-----|
| `instagram-intelligence-suite` | Comments scraping + classification |
| EvolutionAPI | DM/WhatsApp outreach |
| CRM | Registro e tracking de leads |
| Claude (@analyst) | Classificação de intent |

---

*Orion orchestrator — VENDAS squad*
