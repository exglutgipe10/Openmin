---

type: concept
title: "Análise — Skills Spartanas"
date_created: 2026-04-13
date_updated: 2026-04-22
source_count: 7
tags: [skills, aiox, instagram-nirvana, skill-creator, analise]
status: draft

---

# Análise — Skills Spartanas

## Visão Geral

3 skills principais no ecossistema de William:

| Skill | Tamanho | Propósito | Status |
|-------|---------|-----------|--------|
| `skill-creator` | 485 linhas | Criar e melhorar skills | Madura, com evals |
| `aiox-god-mode` | 605 linhas | Orquestrar agentes e squads | Estruturada, hierárquica |
| `instagram-nirvana` | 610 linhas | Marketing digital Instagram | Executiva, workflows |

---

## skill-creator

### O que faz
Framework completo para criar skills do zero com testes, evals, e iteração.

### Pontos Fortes
- Workflow bem definido (draft → test → review → improve)
- Eval viewer com benchmark visual
- Descrição otimizável via `run_loop`
- Suporte a Cowork (headless)
- Avaliação qualitativa E quantitativa

### Fraquezas Identificadas
- Foca em skills para **Claude Code**, não para o ecossistema Spartano (Hermes)
- Métricas de "triggers" são baseadas em como o Claude invoca skills — não no Hermes
- Sem contexto de multi-agente ou integração com vault

### Oportunidades
- Adaptar o framework de evals para medir performance de skills no Hermes Agent
- Criar padrão de "skill Spartana" com estrutura compatível
- Integrar com spartano-vault como fonte de verdade

---

## aiox-god-mode

### O que faz
Framework de orquestração com 12 personas e hierarquia EVY > ORION > SQUADS > AGENTES.

### Pontos Fortes
- Hierarquia clara e bem definida
- 12 personas com papéis definidos
- Classificação de intenção (OPERATE/CREATE/CONFIGURE)
- Matriz de agentes detalhada
- Evy como "Rainha" — alinhado com a persona atual

### Fraquezas Identificadas
1. **EVY listed as separate from the system** — there's confusion about whether Evy is the skill operator or the user themselves
2. **Gatilhos em português demais** — many triggers are in Portuguese which may not work in all contexts
3. **Não explica COMO Orion executa de fato** — the skill says "Orion executes AIOX-GOD-MODE" but doesn't explain the actual mechanism
4. **Comandos da Rainha** (`/evy`, `/projetos`) — 这些 are slash commands but the skill doesn't explain how to register them
5. **No connection to actual tooling** — doesn't explain how agents are actually created (which tool/command)
6. **"SPARTAN-COMMAND" appears in diagram** but isn't explained anywhere
7. Evy is described as "operador supreme" AND "interface primary com usuario" — conflating two different roles

### Oportunidades
- Clarify the relationship between Evy (skill operator) and William (user)
- Add actual execution commands (how to invoke Orion, how to create squads)
- Add integration points with the vault
- Add real examples of the 9-phase pipeline

---

## instagram-nirvana

### O que faz
Sistema completo de marketing digital para Instagram — análise competitiva, carrosséis, copy, funis.

### Pontos Fortes
- Workflows bem definidos (W01-W03)
- Templates HTML/CSS prontos
- Formato de entrega estruturado
- "Modo direto" — sem enrolação
- Integração com design system

### Fraquezas Identificadas
1. **Muito conteúdo, pouco tagging** — description tem 610 linhas mas não tem exemplos de output
2. **Não explica como extrair os dados** — fala "faço busca no Instagram" mas não diz como (browser? API? web scraping?)
3. **Carrossel HTML não é output natural** — o usuário quer screenshot ou HTML? Ambíguo
4. **Sem conceito de "cliente"** — toda a skill assume que William é o usuário final, não que ele usa isso para atender clientes
5. **Não menciona integração com vault** — não há ponte para salvar análises
6. **Concurrent execution não mencionada** — para múltiplos concorrentes, faria sentido并行
7. **W01/W02/W03 não cobrem analytics** — não há workflow para medir resultados de posts

### Oportunidades
- Adicionar workflow W04 para analytics e mensuração
- Especificar tooling (browser tool para scraping, web search para inteligência)
- Adicionar ponte para vault (salvar análises automaticamente)
- Criar formato de "relatório competitivo" como nota de vault

---

## Plano de Refinamento

### Fase 1 — Documentar o Framework (Hoje)
- [ ] Criar nota `AIOX-Framework` no vault explicando como Orion funciona
- [ ] Mapear comandos AIOX disponíveis (create-agent, squad-from-objective, etc)
- [ ] Criar nota `Spartano-Skills-Padrao` com estrutura

### Fase 2 — Refinar aiox-god-mode (Esta semana)
- [ ] Separar "Evy como persona" de "Evy como skill operator"
- [ ] Adicionar seção de COMO EXECUTAR (comandos reais)
- [ ] Adicionar exemplos práticos
- [ ] Integrar com spartano-vault
- [ ] Criar ponte para skill-creator (usar o framework de evals)

### Fase 3 — Refinar instagram-nirvana (Esta semana)
- [ ] Adicionar workflow W04 (Analytics)
- [ ] Especificar tooling (browser tool para scraping)
- [ ] Adicionar ponte para vault (salvar como nota)
- [ ] Adicionar examples na description (mais triggery)

### Fase 4 — Integrar com Cérebro Spartano
- [ ] Criar skill `cerebro-spartano` que integra todas as outras
- [ ] Adicionar cron jobs para inteligência competitiva automática
- [ ] Criar squad dedicado para manter o vault atualizado

---

## Métricas de Sucesso

Para medir se as skills estão sendo efetivas:

| Skill | Métrica | Meta |
|-------|---------|------|
| skill-creator | Skills criadas/refinadas por semana | 2+ |
| aiox-god-mode | Squads criados via AIOX | 1+ por projeto |
| instagram-nirvana | Análises salvas no vault | 3+ por semana |
| Todas | Tempo para entregar resultado | < 5 min por 요청 |

---

## Prioridade de Execução

1. **HIGH**: Refinar `aiox-god-mode` — é o sistema nervoso da operação
2. **HIGH**: Refinar `instagram-nirvana` — vai直接影响 faturamento
3. **MEDIUM**: Adaptar `skill-creator` para contexto Spartano
4. **LOW**: Criar skill de integração `cerebro-spartano`

---

*Última atualização: 2026-04-13*

## Ligações
- [[wiki/concepts/llm-wiki-pattern]] — Aplicação prática: análise é compilação layer
