---

type: concept
title: "Automação de Marketing"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 4
tags: [automacao, marketing, lead, nutricao, funnel]
status: draft

---

# Automação de Marketing

## TL;DR

**Automação de Marketing** é usar software para executar tarefas de marketing de forma automática — sem intervenção humana manual. Isso inclui envio de e-mails, segmentação de leads, nutrição de oportunidades e reporting.

## Conceito

Automação de marketing substitui tarefas repetitivas manuais por fluxos inteligentes que executam na hora certa, para a pessoa certa.

Exemplo: em vez de o vendedor enviar e-mail manualmente para cada novo lead, a automação envia uma sequência inteira baseada em comportamento — sem o vendedor precisar fazer nada.

## Pilares da Automação de Marketing

### 1. Captura de Leads
- Formulários em landing pages
- Lead magnets (ebooks, checklists, webinars)
- Captura inteligente (exit intent, scroll depth)

### 2. Segmentação
- Classificar leads por perfil (ICP), comportamento, estágio do funil
- Tags dinâmicas baseadas em ações
- Score de lead (Lead Scoring)

### 3. Nutrição (Nurturing)
- Sequências de e-mail baseadas em comportamento
- Envio na hora certa (time to lead ideal)
- Conteúdo progressivo (ToFu → MoFu → BoFu)

### 4. Conversion
- Follow-up automático baseado em sinais de interesse
- Retargeting via e-mail ou WhatsApp
- Oferta no momento certo

### 5. Análise e Otimização
- Tracking de métricas (open rate, CTR, conversão)
- A/B testing de sequências
- ROI tracking por campanha

## Ferramentas de Automação

| Ferramenta | Foco | Preço |
|------------|------|-------|
| **RD Station** | Inbound + automação (LATAM) | R$ 200-2000/mês |
| **HubSpot** | Marketing + vendas + service | Freemium → $800/mês |
| **Mailchimp** | E-mail marketing + automação | Freemium → $299/mês |
| **N8N + Custom** | Workflows customizados | Gratuito (self-hosted) |
| **ActiveCampaign** | Automação avançada | $9 → $149/mês |

## Automação de Marketing vs CRM

| Aspecto | Automação de Marketing | CRM |
|---------|----------------------|-----|
| **Foco** | Aquisição e nutrição de leads | Gestão de clientes e pipeline |
| **Quando entra** | Topo do funil (descoberta) | Topo → fundo do funil |
| **O que faz** | E-mails, sequências, segmentos | histórico, oportunidades, tarefas |
| **Usuário principal** | Marketing | Vendas |
| **Integração** | Gera leads qualificados para o CRM | Recebe leads qualificados da automação |

**Juntos:** Automação de Marketing gera leads → CRM qualifica e gerencia → ambos se alimentam

## Funil Automatizado (Exemplo)

```
Lead baixa ebook → Tag "ebook-baixado"
       ↓
Dia 1: E-mail de agradecimento + conteúdo complementar
       ↓
Dia 3: E-mail com problema que o ebook resolve
       ↓
Dia 7: Pergunta se quer conversa (CTA para call)
       ↓
Se abriu e-mails → Score +10, move para "quente"
Se não abriu → E-mail diferente (A/B)
       ↓
Se agendou call → Tag "qualificado", notifica vendedor
Se não agendou → Exit da sequência (reativação futura)
```

## Métricas de Automação

- **Taxa de conversão lead → cliente** (por sequência)
- **Open Rate / CTR** (engajamento por e-mail)
- **Time to Lead** (tempo entre captura e primeiro contato)
- **ROI da automação** (receita gerada vs custo da ferramenta)
- **Lead Scoring Accuracy** (quando os leads qualificados realmente fecham)

## Conexões

- [[wiki/concepts/segmentacao]] — segmentação é requisito para automação efetiva
- [[wiki/concepts/personalizacao]] — personalização é o nível acima da automação genérica
- [[wiki/concepts/metricas]] — métricas provam o ROI da automação
- [[wiki/concepts/crm]] — CRM e automação de marketing se complementam
- [[wiki/concepts/funil-de-vendas]] — automação opera em todo o funil
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N como ferramenta de automação

## Backlinks

- [[wiki/concepts/crm]] — CRM recebe leads da automação de marketing
- [[wiki/concepts/funil-de-vendas]] — automação opera em todas as etapas do funil
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N como hub de automação Spartano