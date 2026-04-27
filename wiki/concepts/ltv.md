---

type: concept
title: "LTV"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 14
tags: [ltv, lifetime-value, cliente, retencao, receita]
status: draft

---

# LTV

## TL;DR

**LTV (Lifetime Value)** é o valor total que um cliente gera para a empresa durante todo o relacionamento. É a métrica que responde: "quanto cada cliente vale ao longo do tempo?" Conhecer o LTV permite entender quanto você pode gastar para adquirir e servir cada cliente.

## Conceito

```
LTV = ARPU × Vida útil média do cliente × Margem bruta
```

### Exemplo
- ARPU (Average Revenue Per User): R$ 500/mês
- Vida útil média: 24 meses
- Margem bruta: 60%

LTV = 500 × 24 × 0.60 = **R$ 7.200**

Cada cliente gera R$ 7.200 de lucro ao longo do relacionamento.

## Como Calcular LTV

### Método 1: Receita (sem considerar margem)
```
LTV = ARPU × Vida útil média
```

### Método 2: Lucro (mais preciso)
```
LTV = ARPU × Vida útil × Margem bruta
```

### Método 3: Churn-based (SaaS)
```
LTV = ARPU / Churn Rate
```

Exemplo: ARPU R$ 500, Churn 3% (mensal)
LTV = 500 / 0.03 = R$ 16.666

### Método 4: Histórico (data-driven)
```sql
SELECT 
    customer_id,
    SUM(revenue) as total_revenue
FROM subscriptions
GROUP BY customer_id
HAVING status = 'churned'
ORDER BY total_revenue DESC;
```
Média dos clientes churnados = LTV real.

## LTV e o Bootcamp

Na aula sobre Fidelização e LTV (raw/Anotações/Fidelização e LTV.md):

- **Fidelização** = manter cliente engajado por mais tempo
- **LTV** = consequência financeira da fidelização
- Quanto mais fiel o cliente, **maior o LTV**, maior o lucro

### Metáfora
> "Cliente fiel é como um amigo que está sempre por perto, contribui com a convivência e ainda traz outros amigos. O LTV é a **riqueza acumulada** dessa amizade."

## LTV vs CAC

| Métrica | Pergunta | Target |
|---------|-----------|--------|
| **LTV** | "Quanto cada cliente me gera?" | Maximizar |
| **CAC** | "Quanto gastei para pegar?" | Minimizar |
| **LTV:CAC** | "Vale a pena?" | > 3:1 |

### Exemplo: agência de R$ 3.000/mês

```
Clientes:
- Comum (60%): contratou 6 meses, churnou
  LTV: R$ 18.000
- Retido (40%): contratou 24+ meses
  LTV: R$ 72.000+

LTV médio: ~R$ 40.000
CAC: ~R$ 3.000
LTV:CAC: ~13x ← muito saudável
```

## Como Aumentar LTV

| Estratégia | Como | Impacto |
|------------|------|---------|
| **Aumentar preço** | Upgrade de plano, aumento anual | Alto |
| **Cross-sell** | Vender serviços complementares | Médio |
| **Upsell** | Migrar para plano superior | Médio |
| **Reduzir churn** | Melhorar onboarding, atendimento | Alto |
| **Expandir escopo** | Projeto → gestão mensal | Alto |
| **Referral** | Cliente indica e ganha desconto | Baixo custo |

## LTV por Segmento

| Segmento | LTV | Comportamento |
|----------|-----|---------------|
| **Enterprise** | R$ 100.000+ | Longo ciclo, alto valor |
| **Mid-market** | R$ 20.000-100.000 | Ciclo médio, recorrente |
| **SMB** | R$ 5.000-20.000 | Ciclo curto, sensível a preço |
| **One-time** | R$ 1.000-5.000 | Projeto único, difícil repetir |

## LTV e Precificação

Conhecendo o LTV, você sabe:
- Quanto pode cobrar pelo serviço
- Quanto pode investir em aquisição (CAC)
- Qual a saúde financeira do negócio

### Exemplo: Spartano Offer
- LTV do cliente óptico: R$ 30.000 (24 meses)
- LTV:CAC ideal: 3x
- CAC máximo: R$ 10.000 por cliente
- Então, proposta de R$ 3.000/mês é viável se o ciclo for longo o suficiente.

## LTV: Métricas Complementares

| Métrica | Definição | Importância |
|---------|-----------|-------------|
| **ARPU** | Receita média por usuário | Base do LTV |
| **Churn Rate** | % cancelamentos | Vida útil depende do churn |
| **NPS** | Satisfação | Prediz retenção |
| **NRR** | Net Revenue Retention | Crescimento sem novos clientes |
| **Payback** | Tempo para recuperar CAC | Liquidez do negócio |

## Segmentação por LTV

| Segmento LTV | Estratégia |
|--------------|-----------|
| **Alto LTV (> R$ 50k)** | VIP treatment, renewals, upsell |
| **Médio LTV (R$ 10-50k)** | Nutrição, cross-sell, referral |
| **Baixo LTV (< R$ 10k)** | Automação, eficiência, upsell ou exit |

## Armadilhas

1. **LTV baseado em ARPU sem churn** — cliente não está ativo ainda
2. **Ignorar margem** — receita não é lucro
3. **Média sem segmentação** — mistura clientes bons e ruins
4. **Não considerar tempo** — R$ 10k em 12 meses é diferente de 5 anos

## Conexões

- [[wiki/concepts/fidelizacao-e-ltv]] — fidelização aumenta LTV diretamente
- [[wiki/concepts/cac]] — LTV:CAC é a relação mais importante (> 3:1)
- [[wiki/concepts/roi]] — LTV contribui para ROI total
- [[wiki/concepts/retencao-de-clientes]] — retenção estende vida útil → LTV maior
- [[wiki/concepts/metricas]] — LTV é métrica-chave de valor do cliente
- [[wiki/concepts/kpis]] — LTV é KPI de saúde do negócio

## Backlinks

- [[wiki/concepts/fidelizacao-e-ltv]] — fidelização é o mecanismo para aumentar LTV
- [[wiki/concepts/cac]] — LTV:CAC é a relação cardinal (meta > 3:1)
- [[wiki/concepts/retencao-de-clientes]] — retenção estende vida útil e aumenta LTV
- [[wiki/concepts/precificacao-estrategica]] — LTV informa estratégia de precificação