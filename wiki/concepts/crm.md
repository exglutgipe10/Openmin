---
type: concept
title: "CRM"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 4
tags: [crm, relacionamento, cliente, gestao, automacao, vendas, ferramentas]
status: stable
---

# CRM

CRM (Customer Relationship Management) é simultaneamente uma estratégia e uma ferramenta para gerenciar o relacionamento com clientes — centralizando informações, interações e histórico em um só lugar. A metáfora central: **"caderno mágico de clientes"** que sabe a melhor hora de ligar, o que oferecer e o que evitar.

## Key Concepts

### Definição

CRM é:
- **Estratégia** — abordagem sistemática para gerenciar cada interação com cliente ou lead
- **Ferramenta** — software que automatiza e documenta essa estratégia

### O que um CRM faz na prática

| Função | Exemplo |
|---|---|
| **Organizar contatos** | Segmentar por nicho, comportamento, estágio no funil |
| **Rastrear interações** | Cada DM, e-mail, reunião logged com data e conteúdo |
| **Automatizar follow-ups** | Lembretes automáticos quando cliente está sem contato há X dias |
| **Acompanhar vendas** | Pipeline visual: lead → qualificação → proposta → negociação → fechado |
| **Personalizar comunicação** | Histórico completo permite retomar conversas do ponto certo |
| **Integrar com chatbots** | Dados do CRM alimentam respostas personalizadas |

### O Caderno Mágico

> CRM é o "caderno mágico" que avisa melhor hora de ligar, o que oferecer e o que evitar.

Esse "mágico" vem de:
- **Dados centralizados** — não precisa perguntar ao cliente "em que paramos?"
- **Automação inteligente** — triggers baseados em comportamento (ex: 7 dias sem abrir e-mail → follow-up diferente)
- **Previsibilidade** — saber quais deals estão progredindo e quais estão estagnados

### CRM no Pipeline Spartano

O CRM é o destino final dos dados coletados pela [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]]:

```
Instagram Scraper → Classificação (QUENTE/MORNO/FRIO) → CRM
                                                    → EvolutionAPI (DM)
```

Campos registrados no CRM para cada lead:
- `username` — identificador do lead
- `tier` — QUENTE / MORNO / FRIO
- `texto` — conteúdo original do comentário
- `source` — de qual post/perfil veio

## Related Concepts

- [[wiki/concepts/instagram-intelligence-suite|Instagram Intelligence Suite]] — fonte de dados para o CRM
- [[wiki/concepts/evolution-api|EvolutionAPI]] — complementa com entrega de DM/WhatsApp
- [[wiki/concepts/lead-classification|Lead Classification]] — critério de qualificação dos leads no CRM
- [[wiki/concepts/retencao-de-clientes|Retenção de Clientes]] — CRM habilita retenção via follow-up
- [[wiki/concepts/atendimento-claro|Atendimento Claro]] — CRM como ferramenta de atendimento consistente

## Related Sources

- [[wiki/sources/anotacoes/crm-customer-relationship-management|CRM (primary source)]]
- [[wiki/sources/anotacoes/captura-inteligente-de-leads|Captura Inteligente de Leads]]
- [[wiki/sources/anotacoes/experiencia-do-cliente|Experiência do Cliente]]
- [[wiki/sources/anotacoes/automacao-de-atendimento|Automação de Atendimento]]
- [[wiki/sources/squads/squad-vendas|Squad Vendas]] — usa CRM no workflow de prospecção
