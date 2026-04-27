---

type: concept
title: "Segmentação"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 5
tags:
  - audiencia
  - lead
  - marketing
  - personalizacao
  - segmentacao
status: draft
---


# Segmentação

## TL;DR

**Segmentação** é dividir sua audiência em grupos menores com características similares para enviar mensagens mais relevantes. Quanto melhor a segmentação, maior a conversão e menor o desperdício de recursos.

## Conceito

Não fale com todos da mesma forma. Segmentação permite **enviar a mensagem certa para a pessoa certa no momento certo**.

Exemplo: em vez de enviar um e-mail genérico para 10.000 contatos, você envia 5 versões diferentes para 2.000 pessoas cada — cada uma com mensagem relevante para seu perfil.

## Tipos de Segmentação

### 1. Segmentação Demográfica
- Idade, gênero, localização
- Cargo, empresa, setor
- Renda, família

### 2. Segmentação Comportamental
- Comprou / não comprou
- Visitou pricing page / não visitou
- Abriu e-mail / não abriu
- Visitou recently / last 7 days

### 3. Segmentação por Estágio do Funil
- **ToFu (Top of Funnel):** Awareness, educação
- **MoFu (Middle of Funnel):** Consideração, comparação
- **BoFu (Bottom of Funnel):** Decisão, fechamento

### 4. Segmentação Psicográfica
- Valores, crenças, objetivos
- Medos, dores, aspirações
- Estilo de comunicação preferido

### 5. Segmentação por ICP (Ideal Customer Profile)
- Empresas com características específicas
- decisores com perfil definido
- fit com oferta (problema × capacidade × timing)

## Critérios de Segmentação no CRM

| Campo | Exemplo |
|-------|---------|
| **Tag** | "ebook-baixado", "demo-agendado", "quente" |
| **Estágio** | "descoberta", "consideração", "proposta" |
| **Setor** | "óptica", "farmácia", "restaurante" |
| **Ticket médio** | "< R$ 1k", "R$ 1k-5k", "> R$ 5k" |
| **Recência** | "ativo 7 dias", "inativo 30 dias" |
| **Score** | 0-100 baseado em engajamento |

## Segmentação no N8N / Supabase

```sql
-- Segmento: leads quentes (score > 50, atividade últimos 7 dias)
SELECT * FROM leads
WHERE score > 50
  AND last_activity > NOW() - INTERVAL '7 days'
  AND stage = 'consideracao'
```

```json
// N8N - Filtro de split
{{ $json.score > 50 && $json.last_activity > new Date(Date.now() - 7*24*60*60*1000) }}
```

## Exemplo Prático: Nutrição de Leads

```
Segmento "Frio" (score 0-20):
→ Sequência de reativação (e-mail 1x por semana)
→ Oferta de conteúdo gratuito

Segmento "Morno" (score 21-60):
→ Sequência de nutricao (3 e-mails em 10 dias)
→ CTA para call de descoberta

Segmento "Quente" (score 61-100):
→ Sequência de fechamento (e-mail + WhatsApp)
→ Convite para demonstração

Segmento "Cliente":
→ Upsell e cross-sell
→ Programa de fidelidade
```

## Segmentação vs Personalização

| Aspecto | Segmentação | Personalização |
|---------|-------------|----------------|
| Granularidade | Grupos | Individuo |
| Mensagem | Igual para grupo | única para pessoa |
| Esforço | Médio | Alto |
| Conversão | boa | Excelente |

**Segmentação** é pré-requisito para **personalização** em escala.

## Métricas de Segmentação

- **Taxa de conversão por segmento** — qual segmento mais converte
- **LTV por segmento** — qual segmento tem maior valor lifetime
- **Engajamento por segmento** — open rate, CTR por grupo
- **Churn rate por segmento** — quais segmentos abandonam mais

## Conexões

- [[wiki/concepts/automacao-marketing]] — segmentação é pilar da automação
- [[wiki/concepts/personalizacao]] — segmentação é base para personalização
- [[wiki/concepts/crm]] — CRM armazena dados de segmentação
- [[wiki/concepts/metricas]] — métricas avaliam eficiência da segmentação
- [[wiki/concepts/icp-cliente-ideal]] — ICP é o filtro número 1 para segmentação B2B

## Backlinks

- [[wiki/concepts/automacao-marketing]] — automação usa segmentação paraenviar相关内容
- [[wiki/concepts/crm]] — CRM classifica e gerencia segmentos
- [[wiki/concepts/icp-cliente-ideal]] — ICP define quem é o segmento ideal