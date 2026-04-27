---

type: concept
title: "CAC"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 8
tags:
  - cac
  - cliente
  - custo-aquisicao
  - marketing
  - venda
status: draft
---


# CAC

## TL;DR

**CAC (Customer Acquisition Cost)** é o custo total para adquirir um novo cliente. Inclui tudo: marketing, vendas, tempo de equipe, ferramentas. É a métrica que responde: "quanto custou para cada cliente que entrou?"

## Conceito

```
CAC = Custo Total de Aquisição / Número de Novos Clientes
```

### Exemplo
- Investimento em marketing (R$ 5.000) + custo de vendas (R$ 10.000) = R$ 15.000
- Novos clientes no mês: 10
- CAC = 15.000 / 10 = **R$ 1.500/cliente**

## Componentes do CAC

| Categoria | Itens |
|-----------|-------|
| **Marketing** | Tráfego pago, conteúdo, eventos, ferramentas |
| **Vendas** | Salários, comissões, bônus, ferramentas CRM |
| **Operação** | Tempo de onboarding, setup, integração |
| **Overhead** | Proporção de custos indiretos |

### Exemplo Detalhado
```
Marketing:
  - Meta Ads: R$ 3.000
  - Ferramentas: R$ 500
  Total marketing: R$ 3.500

Vendas:
  - SDR (50% do tempo): R$ 4.000
  - Account Executive (20% do tempo): R$ 3.000
  Total vendas: R$ 7.000

Operação:
  - Onboarding (10 horas × R$ 100): R$ 1.000

Total CAC: R$ 11.500
Novos clientes: 8
CAC: R$ 1.437,50
```

## Tipos de CAC

### Blended CAC
- Inclui todos os canais
- Útil para visão geral

### Channel-specific CAC
- CAC por canal (ex: Meta Ads, SEO, Referral)
- Permite otimizar alocação

```
Meta Ads CAC: R$ 800
SEO CAC: R$ 300
Referral CAC: R$ 150

→ Referral é mais eficiente, mas volume é limitado
→ SEO é escalável com CAC baixo
```

## CAC vs LTV

| Métrica | Definição | Pergunta |
|---------|-----------|----------|
| **CAC** | Custo para adquirir | Quanto gastei para cada cliente? |
| **LTV** | Valor que cliente gera | Quanto cada cliente me traz? |
| **LTV:CAC** | Relação valor/custo | Vale a pena adquirir clientes? |

### Targets
- **LTV:CAC > 3:1** — saudável para SaaS B2B
- **LTV:CAC > 1:1** — no mínimo se paga
- **LTV:CAC < 1:1** — queimando dinheiro

### Payback Period
```
CAC Payback = CAC / (ARPU × Margem bruto)
```

- CAC: R$ 1.500
- ARPU (receita média): R$ 500/mês
- Margem bruta: 60%
- Payback = 1.500 / (500 × 0.60) = 5 meses

**Meta:** payback < 12 meses (B2B typical)

## Como Reduzir CAC

| Tática | Como |
|--------|------|
| **Melhorar conversão** | Landing pages, CRO, follow-up mais rápido |
| **Segmentar melhor** | Focar em ICPs que convertem mais |
| **Referral** | Incentivar indicação (custo menor) |
| **Automação** | Reduzir tempo de vendas manual |
| **Nurturing** | Aquecer leads antes da venda |
| **Retenção** | Clientes duradouros diluem CAC |

## CAC no Funil Spartano

```
1. MQL (R$ 50-100) — MarketingQualified Lead
2. SQL (R$ 200-400) — Sales Qualified Lead  
3. Oportunidade (R$ 500-1.000) — dentro do funil vendas
4. Cliente (R$ 1.500-3.000) — CAC final
```

Cada etapa do funil adiciona custo, então otimizar etapas anteriores reduz CAC final.

## CAC e Preço do Serviço

| CAC | Posicionamento | Estratégia |
|-----|---------------|-----------|
| **< R$ 500** | Volume, produto digital | Escalabilidade, automação massiva |
| **R$ 500-2.000** | Mid-market, serviços | Efficiência, CRO |
| **R$ 2.000-10.000** | Enterprise, high-ticket | Vendas consultivas, relacionamento |
| **> R$ 10.000** | Ultra premium | Vendas complexas, longo cycle |

## Armadilhas com CAC

1. **Não incluir todos os custos** — só contar ads, ignorar salário da equipe
2. **Médias enganosas** — CAC blend pode mascarar canal caro
3. **Ignorar tempo de ciclo** — CAC pago hoje, cliente fecha em 6 meses
4. **Confundir CAC com CPA** — CPA é por lead, CAC é por cliente

## Métricas Relacionadas

| Métrica | Relação |
|---------|---------|
| **LTV** | LTV:CAC é o indicador mais importante |
| **Payback Period** | Derivado do CAC |
| **Blended CAC** | Média de todos os canais |
| **Organic CAC** | Clientes vindos de orgânico (mais barato) |
| **Paid CAC** | Clientes de anúncios (mais caro) |

## Conexões

- [[wiki/concepts/ltv]] — LTV:CAC é a relação mais importante (meta > 3:1)
- [[wiki/concepts/roi]] — CAC é parte do investimento no cálculo de ROI
- [[wiki/concepts/metricas]] — CAC é uma das métricas mais importantes de aquisição
- [[wiki/concepts/kpis]] — CAC é KPI de marketing e vendas
- [[wiki/concepts/funil-de-vendas]] — CAC se acumula em cada etapa do funil

## Backlinks

- [[wiki/concepts/ltv]] — LTV:CAC é a relação cardinal (meta > 3:1)
- [[wiki/concepts/roi]] — CAC faz parte do cálculo de ROI
- [[wiki/concepts/funil-de-vendas]] — CAC se acumula através do funil
- [[wiki/concepts/fidelizacao-e-ltv]] — LTV dilui o impacto do CAC ao longo do tempo