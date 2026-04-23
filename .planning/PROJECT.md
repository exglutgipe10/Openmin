# Spartana — Sistema de IA Operacional para PMEs

## What This Is

Spartana é um **sistema de inteligência operacional** que combina uma base de conhecimento estruturada (método Karpathy) no Obsidian com agentes de IA autônomos (Hermes + Paperclip + Claude Code). O resultado: o negócio ganha um "segundo cérebro" que aprende, executa tarefas e libera o dono para o que importa.

**MVP interno focado no Agente de Atendimento** — primeiro para os negócios do operador (delivery de costela + agência de growth), depois replicável para clientes B2B.

## Core Value

**Criar a maior empresa de Growth do Brasil usando IA operacional** — com sistema que aprende a operar negócios, não apenas gerencia campanhas.

## Requirements

### Active

- [ ] Vault Spartana configurado com estrutura Karpathy (raw/wiki/outputs)
- [ ] Agente de Atendimento funcionando no WhatsApp via EvolutionAPI
- [ ] Agente Ingestor processando documentos brutos → wiki
- [ ] Agente Operacional gerando relatórios diários automáticos
- [ ] Paperclip como control plane (budget, audit, orchestration)
- [ ] Hermes Agent como runtime de execução
- [ ] 3 agentes ativos auditados e funcionando

### Out of Scope

- Cliente B2B antes do MVP interno validar — foco estrito no interno
- Mobile app ou interface própria — Obsidian é suficiente por enquanto
- Integrações com ERP/PDV — só WhatsApp + Google Sheets no MVP
- SaaS ou productizacao antes de validar product-market fit interno

## Context

- **Stack de agentes:** Hermes Agent (runtime) + Paperclip (control plane) + Claude Code (execução)
- **Base de conhecimento:** Obsidian vault com método Karpathy (raw → wiki → outputs)
- **Integração WhatsApp:** EvolutionAPI (instância `secretaria-v3` já configurada)
- **Negócios do MVP:** delivery de costela + agência de growth (operador)
- **PRD de referência:** documento completo em `spartana-prd.md` (raiz do projeto)
- **Memória de projeto anterior:** Caixa-Rápido-MVP (substituído por Spartana)

## Constraints

- **Telefone/WhatsApp:** EvolutionAPI é o canal principal de atendimento
- **Stack de IA:** Hermes + Paperclip + Claude API (não trocar por alternativas)
- **Metodologia:** Karpathy (raw/wiki/outputs) — é a base, não é opcional
- **Timeline MVP:** validar sistema interno rodando em 60 dias
- **Budget LLM:** ≤ R$ 300/mês para todos os agentes combinados
- **Obsidian:** interface humana primária — não desenvolver dashboard próprio

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| MVP interno antes de B2B | Validar com histórico próprio antes de vender | — Pending |
| Agente Atendimento primeiro | Impacto imediato no delivery + aprendizado rápido | — Pending |
| Hermes + Paperclip + Claude Code | Stack definida no PRD, não reinventar | — Pending |
| Obsidian como interface | Simplicidade, vault = repositório Git | — Pending |
| Karpathy 3 camadas | Raw/wiki/outputs — não pular etapas | — Pending |
