---

type: concept
title: "ROI"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 7
tags: [roi, retorno, investimento, financeiro, lucratividade]
status: draft

---

# ROI

## TL;DR

**ROI (Return on Investment)** mede o retorno gerado por um investimento. É a métrica fundamental para decidir se vale a pena alocar recursos (dinheiro, tempo, people) em uma ação ou projeto.

## Conceito

```
ROI = (Receita gerada - Custo do investimento) / Custo do investimento × 100
```

### Exemplo
- Investimento: R$ 10.000 em campanhas
- Receita gerada: R$ 40.000
- ROI = (40.000 - 10.000) / 10.000 = 3.0 = **300%**

Cada R$ 1 investido retornou R$ 3.

## Tipos de ROI

### ROI de Marketing
```
ROI de Campanha = (Receita da campanha - Custo da campanha) / Custo da campanha
```

### ROI de Projeto/Cliente
```
ROI para cliente = (Benefício econômico - Custo do projeto) / Custo do projeto
```

### ROAS (Return on Ad Spend)
```
ROAS = Receita / Investimento em ads
```
- ROAS 4x = Para cada R$ 1 em ads, R$ 4 de receita

## Por Que Só ROI Não Basta (BC Aula 16)

Na Aula 16 do Bootcamp, Kelvin destaca: **só ROI não importa**. Por quê?

1. **ROI alto mas valor absoluto pequeno** — R$ 100 investidos, R$ 200 retorno. ROI 100%. Mas só ganhou R$ 100.

2. **ROI alto mas margem baixa** — muitas vendas, pouco lucro por unidade.

3. **ROI alto mas não escalável** — funciona para um cliente, não para 100.

O que importa é:
- **Margem bruta** — quanto sobra depois dos custos diretos
- **Valor absoluto** — quanto gerou de receita/profit
- **Escalabilidade** — funciona em volume?

## ROI em Diferentes Contextos

| Contexto | O que medir | Meta |
|----------|------------|------|
| **Tráfego pago** | ROAS | > 3x |
| **Automação** | Tempo salvo × valor hora | Payback em < 6 meses |
| **CRM** | Aumento de conversão × ticket médio | Payback em < 12 meses |
| **Treinamento** | Produtividade aumentada | Payback em < 12 meses |
| **Projeto** | Impacto no resultado do cliente | > 300% |

## ROI vsOutras Métricas

| Métrica | O que mede | Limitação |
|---------|-----------|----------|
| **ROI** | Retorno percentual do investimento | Não mostra valor absoluto |
| **ROAS** | Receita por R$ em ads | Não considera lucro (só receita) |
| **LTV** | Valor total do cliente | Longo prazo, não imediato |
| **NPV** | Valor presente líquido | Complexo, inclui custo de capital |
| **IRR** | Taxa interna de retorno | Técnico, difícil de explicar |

## Calculadora de ROI

```javascript
// ROI Campaign
const investimento = 10000;
const receita = 40000;
const custos_diretos = 5000; // produção, entrega, etc.

const lucro = receita - custos_diretos;
const roi = (lucro - investimento) / investimento * 100;

console.log(`ROI: ${roi.toFixed(1)}%`); // ROI: 150%
console.log(`LUCRO: R$ ${lucro - investimento}`); // R$ 25.000
```

## ROI na Agência Spartana

| Serviço | Meta ROI para Cliente |
|---------|----------------------|
| **Tráfego Pago** | ROAS > 4x (cliente) |
| **Automação** | ROI > 200% em 6 meses |
| **Growth Advisor** | ROI > 300% no primeiro ano |
| **Vendas/SDR** | ROI > 150% (aumento de pipeline) |

## Framework de Decisão Baseado em ROI

```
Se ROI > 300% → Escalar (aumentar investimento)
Se ROI 150-300% → Manter (otimizar antes de escalar)
Se ROI 50-150% → Revisar (analisar gargalos)
Se ROI < 50% → Parar (reconsiderar a estratégia)
```

## ROI e o Ciclo de 4 Etapas

Cada etapa do Método das 4 Etapas tem ROI diferente:

1. **Exploração** — ROI varies, testa muitas hipóteses
2. **Lapidação** — ROI sobe conforme otimiza winners
3. **Escala** — ROI maximiza (investimento pesado no que funciona)
4. **Extração** — ROI sobe (lucrar na base existente, baixo custo)

## Armadilhas de ROI

1. **Medir curto prazo** — ROI de 30 dias pode ser baixo, mas 12 meses é alto
2. **Ignorar custos ocultos** — hora de pessoas, manutenção, overhead
3. **Atribuição incorreta** — crédito dado ao canal errado
4. **Confundir receita com lucro** — venda não é lucro

## Conexões

- [[wiki/concepts/cac]] — CAC é parte do cálculo de ROI
- [[wiki/concepts/ltv]] — LTV é o retorno total, ROI é retorno percentual
- [[wiki/concepts/metricas]] — ROI é uma métrica financeira
- [[wiki/concepts/kpis]] — ROI é KPI de projetos e campanhas
- [[wiki/concepts/otimizacao]] — otimizar é aumentar ROI
- [[wiki/concepts/conversao]] — conversão aumenta receita → aumenta ROI

## Backlinks

- [[wiki/concepts/cac]] — CAC é parte do investimento no cálculo de ROI
- [[wiki/concepts/metricas]] — ROI é uma das métricas mais importantes
- [[wiki/concepts/funil-de-vendas]] — cada etapa do funil contribui para o ROI total