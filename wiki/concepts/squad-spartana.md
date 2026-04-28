---
type: concept
title: "Squad Spartana"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 1
tags: [squad, spartana, agents, AIOS, orchestration, special ops]
status: draft
---

# Squad Spartana

> Unidades operacionais de agentes AIOS organizadas sob princípios de operações especiais — cada squad com especialidade, líder designado e workflow definido.

## Definição

Um Squad Spartana é uma célula operacional composta por agentes AIOS (Artificial Intelligence Operating System) especializados em um domínio específico. Squads são inspirados em estruturas de operações especiais: pequenos, altamente especializados, autônomos na execução, mas coordenados por um comando central.

## Estrutura de um Squad

Cada squad segue uma estrutura padrão:

1. **Líder (@membro)** — Responsável pela delivery e interface com o orquestrador
2. **Especialidade** — Domínio técnico do squad (MIDIA-PAGA, CRIACAO, VENDAS, INTELIGENCIA, OPERACOES)
3. **Capabilities** — Skills específicas que o squad pode executar
4. **Workflow** — Processo operacional do squad
5. **Dependencies** — Outros squads que fornecem inputs
6. **Outputs** — Artefatos entregues ao sistema

## Squad MIDIA-PAGA (Exemplo Completo)

**Líder:** @morgan — Product Manager

**Missão:** Construir audiência qualificada e executar campanhas pagas de alto ROAS (Return on Ad Spend) para gerar leads e conversões.

**Capabilities:**
- Audience Building: skill `instagram-intelligence-suite` (capability: Followers), actor `scraping_solutions/instagram-scraper-followers-following-no-cookies`, input `Account: ["@concorrente"], dataToScrape: "Followers"`
- Lookalike Discovery: skill `instagram-intelligence-suite` (capability: Hashtags)

**Workflow:**
1. MAPEAR — @morgan coleta seguidores de perfis-alvo (concorrentes, hashtags de nicho)
2. CRIAR — Lookalike audiences baseados nos dados coletados
3. TESTAR — Campanhas com públicos diferentes
4. OTIMIZAR — Análise de ROAS e CPA por público
5. ESCALAR — Ampliar budgets em públicos performáticos

**Estratégia de Audiência:**
- Followers de Concorrentes: interessados diretos → retargeting, lookalike
- Hashtags de Nicho: tema/interesse → campanhas discovery
- Comments (via VENDAS): alta intenção → campanhas de conversão

**Dependências:**
- INTELIGENCIA (@atlas) → dados de audiência de seguidores
- VENDAS (@victor) → dados de comentários de alta intenção
- CRIACAO (@uma) → assets criativos de anúncios

**Tools:** instagram-intelligence-suite, Meta Ads Manager, Google Ads

## Princípios Operacionais

1. **Especialização** — Cada squad domina um domínio, não tenta fazer tudo
2. **Autonomia** — Squad executa sem pedir permissão a cada passo
3. **Coordenação via Orquestrador** — SPARTAN-COMMAND ou Orion coordena fluxos cross-squad
4. **Outputs definidos** — Cada squad sabe exatamente o que entrega e para quem
5. **Dependencies mapeadas** — Inputs de outros squads são claramente identificados

## Orquestração

Squads são coordenados por um orquestrador central ([[SPARTAN-COMMAND]] ou Orion) que:
- Gerencia fluxos entre squads
- Resolves conflitos de prioridade
- Move informações entre squads
- Mantém visão sistêmica

## Relacionamento com Agência

[[agencia-spartana|Agência Spartana]] é o nome da operação completa. Squads são as unidades internas de execução dessa agência. A agência opera como um meta-squad que coordena squads menores.

## Skills Disponíveis para Squads

- `instagram-intelligence-suite` — Scraping de seguidores e hashtags
- `nirvana` — Sistema de marketing digital completo
- `spartano-dev` — Desenvolvimento
- `spartano-sales` — Vendas
- `spartano-growth` — Growth marketing
- `spartano-operations` — Operações

## Related concepts

- [[agencia-spartana]] — A organização que abriga os squads
- [[automacao]] — Ferramentas que habilitam squads (N8N, EvolutionAPI)
- [[meta-ads]] — Domínio do Squad MIDIA-PAGA
- [[SPARTAN-COMMAND]] — Orquestrador central
- [[inteligencia-artificial]] — Base tecnológica dos agentes

## Related sources

- [[wiki/sources/squads/squad-midia-paga]] — Squad documentado com workflow completo
- [[wiki/sources/squads/registry]] — Registro de squads
