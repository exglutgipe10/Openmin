---
type: concept
title: "Métricas"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 1
tags: [metricas, kpis, analytics, dados, performance]
status: draft
---

# Métricas

## TL;DR

**Métricas** são números que medem performance. Métricas certas indicam saúde do negócio; métricas erradas levam a decisões erradas. O segredo é medir o que importa e agir sobre os dados.

## Conceito

Métricas são o **GPS do negócio**. Sem elas, você não sabe onde está, para onde está indo, ou se está no caminho certo.

### Tipos de Métricas

| Tipo | O que mede | Exemplo |
|------|-----------|---------|
| ** vanity metrics** | parecem boas, mas não indicam valor real | Likes, visitas |
| ** actionable metrics** | indicam ação necessária | Conversão, churn |
| ** leading indicators** | prenunciam resultados futuros | Pipeline, engajamento |
| ** lagging indicators** | confirmam resultados passados | Receita, fechamento |

## Métricas de Marketing (KPIs Marketing)

| Métrica | Definição | Como melhorar |
|---------|-----------|---------------|
| **CPL** (Cost per Lead) | Custo para gerar 1 lead | Melhorar ads, segmentação |
| **CPA** (Cost per Acquisition) | Custo para gerar 1 cliente | Otimizar funnel |
| **CPM** (Cost per Mille) | Custo por 1.000 impressões | Otimizar targeting |
| **CTR** (Click-through Rate) | % que clica no anúncio | Melhorar creativo |
| **Conversion Rate** | % que converte em cada etapa | CRO, personalização |
| **ROAS** (Return on Ad Spend) | Receita por R$ investido em ads | Escalar o que funciona |

## Métricas de Vendas

| Métrica | Definição | Benchmark |
|---------|-----------|-----------|
| **Pipeline** | Valor total de oportunidades abertas | — |
| **Win Rate** | % de oportunidades fechadas | 20-40% |
| **Sales Cycle** | Tempo médio do lead ao fechamento | depende do ticket |
| **Average Deal Size** | Ticket médio | — |
| **Quota Attainment** | % da meta batida | > 80% bom |
| **Activity Metrics** | Calls, e-mails, reuniões por vendedor | depende do stack |

## Métricas de Negócio

| Métrica | Definição | Ideal |
|---------|-----------|-------|
| **CAC** (Customer Acquisition Cost) | Custo para adquirir 1 cliente | < LTV/3 |
| **LTV** (Lifetime Value) | Valor que cliente gera ao longo do tempo | > 3× CAC |
| **LTV:CAC** | Relação valor/custo | > 3:1 |
| **Churn Rate** | % de clientes que cancelam | < 5% |
| **MRR/ARR** | Receita recorrente mensal/anual | crescimento > 10% |
| **Net Promoter Score (NPS)** | Satisfação e indicação | > 50 |

## Funil de Métricas End-to-End

```
Tráfego (visitas)
    ↓ Impressões, CPM
Visitantes → Leads (captura)
    ↓ CPL, Conversion rate
Leads → MQLs (qualificação)
    ↓ Taxa qualificação
MQLs → SQLs (qualificação vendas)
    ↓ Taxa aceitação
SQLs → Oportunidades (pipeline)
    ↓ Win rate
Oportunidades → Propostas
    ↓ Close rate
Propostas → Clientes
    ↓ LTV, Churn
Clientes → Renovação/Expansão
```

## Dashboard Spartano

| Dashboard | Métricas | Frequência |
|-----------|---------|-----------|
| **Marketing** | CPL, Conversão, ROAS, Tráfego | Diária |
| **Vendas** | Pipeline, Win rate, Cycle time | Diária |
| **Negócio** | CAC, LTV, MRR, Churn | Semanal |
| **Operação** | Temps de resposta, Erros, Uptime | Real-time |

## Ferramentas de Métricas

| Ferramenta | Uso |
|------------|-----|
| **Google Analytics 4** | Tráfego, comportamento, conversao |
| **Google Data Studio / Looker** | Dashboards customizados |
| **Supabase + N8N** | Métricas de workflow e operacao |
| **CRM (HubSpot, RD Station)** | Métricas de vendas e pipeline |
| **Hotjar / Clarity** | Comportamento no site |

## Princípios para Métricas

1. **Menor é melhor** —追踪 3-5 métricas-chave, não 50
2. **North Star Metric** — 1 métrica que representa sucesso do negócio
3. **Correlação > Casualidade** — não assuma causa sem testar
4. **Sazonalidade** — compare com períodos similares
5. **Segmentação** — métricas por canal, campanha, segmento

## Conexões

- [[wiki/concepts/kpis]] — KPIs são as métricas prioritárias
- [[wiki/concepts/otimizacao]] — métricas indicam o que otimizar
- [[wiki/concepts/conversao]] — métricas de conversão avaliam funil
- [[wiki/concepts/roi]] — ROI é uma métrica financeira chave
- [[wiki/concepts/cac]] — CAC é métrica de aquisição
- [[wiki/concepts/ltv]] — LTV é métrica de valor do cliente
- [[wiki/concepts/metricas]] — self-reference (lista de métricas)

## Backlinks

- [[wiki/concepts/kpis]] — KPIs são as métricas prioritárias do negócio
- [[wiki/concepts/otimizacao]] — dados/métricas alimentam ciclo de otimização
- [[wiki/concepts/cac]] — CAC é uma das métricas mais importantes de acquisition