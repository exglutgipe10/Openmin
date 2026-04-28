---
type: concept
title: "Automações"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 6
tags: [concept, automacao, produtividade, workflow, eficiencia]
status: draft
---

# Automações

> Processos executados por sistemas ou software sem intervenção humana contínua — funcionam como "Funcionário Fantasma" que nunca se cansa, não erra e trabalha 24h/dia em tarefas repetitivas, liberando foco para atividades de maior valor.

## Key Concepts

- **Definição**: Processos que rodam sozinhos em sistemas, sem intervenção humana, economizando tempo e evitando erros.
- **Metáfora do Funcionário Fantasma**: Nunca se cansa, não erra, trabalha 24h/dia executando tarefas repetitivas enquanto você foca no que importa.
- **Aplicações práticas**: Disparar e-mails após compra, agendar postagens em redes sociais, fluxos de atendimento com chatbots, atualizar planilhas automaticamente, qualification de leads via CRM.
- **Stack principal**: EvolutionAPI + N8N + Claude AI para automações; RD Station/Mailchimp/HubSpot para email marketing; Make (Integromat) para landing pages e páginas de captura.
- **n8n como ferramenta de automação visual**: Workflow composer que conecta apps via nós — "linha de montagem automatizada" entre aplicações.
- **Pareto ao Cubo e automação**: Zerar tarefas da "Zona de Merda" (80% que consomem tempo e geram 20% de resultado) — eliminar, automatizar, delegar.
- **ROI de automações**: Questão em aberto — típica em processos comerciais B2B, mas métricas variam por contexto.
- **Zona de Genialidade nunca deve ser automatizada**: Automatizar tarefas administrativas, análise de dados e comunicações padronizadas — mas nunca a criação de valor único.

## Framework/Method

Framework de automação (Pareto ao Cubo):

1. **Mapear tarefas** — Listar todas as tarefas da operação.
2. **Classificar por zona**:
   - Zona 80% (tarefas de alto volume, baixo impacto) → Eliminar ou automatizar
   - Zona 20% (alto impacto) → Proteger e expandir
   - Zona 4% e 0,8% (genialidade) → Nunca automatizar, alocar máximo foco
3. **Implementar automação na camada operacional** — Usar N8N, Make, EvolutionAPI para fluxos.
4. **Medir e iterar** — Acompanhar ROI e ajustar escopo.
5. **Integrar com CRM** — Automação alimenta o CRM; CRM alimenta a estratégia.

**Tipos de automação mais comuns**:
- Captura inteligente de leads (bots, pop-ups contextuais)
- Qualificação de leads (fluxos conversacionais inteligentes)
- E-mail marketing (disparos por comportamento)
- WhatsApp automatizado (bot de pré-atendimento como [[citizenbot]])
- Sincronização de dados (planilhas ↔ CRM ↔ email)

## Related sources
- [[wiki/sources/anotacoes/automacoes|Automações — Fonte primária]] — Definição e metáfora do Funcionário Fantasma
- [[wiki/sources/anotacoes/n8n|n8n — Ferramenta de automação visual]] — Workflow automation tool
- [[wiki/sources/anotacoes/eficiencia-operacional|Eficiência Operacional]] — Revisar, automatizar, eliminar tarefas inúteis
- [[wiki/sources/anotacoes/lei-de-pareto-cubado|Lei de Pareto ao Cubo]] — Framework de classificação para automação
- [[wiki/sources/anotacoes/lei-de-pareto-ao-cubo-insights-essenciais|Lei de Pareto ao Cubo Insights]] — Uso estratégico de IA para automatização
- [[wiki/sources/anotacoes/live-automacoes-make-paginas-captcha|Live - Automações com Make]] — Automatizar landing pages e captura de leads
- [[wiki/sources/agencia-spartana/portfolio-servicos-oticas|Portfolio Serviços Óticas — Spartana]] — WhatsApp automatizado como serviço (R$200-400/mês)
