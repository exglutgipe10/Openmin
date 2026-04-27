---

tipo: project
criado: 2026-04-14
atualizado: 2026-04-15
source_count: 16
tags: [prospeccao, automacao, n8n, whatsapp]
---

# Caixa-Rapido

_Sistema de prospecção automatizada para oticas em MG._

## Status

**Stack em produção:** N8N + EvolutionAPI + NotebookLM + PostgreSQL

## Origem

Criado pelo AIOX (Claude Code). Conteúdo compilado pelo agente, não editado por Evy.

## Arquitetura

```
notebooklm/ → pesquisa empresa + nicho
     ↓
n8n/ → workflows de automacao
     ↓
evolutionapi/ → envio WhatsApp
     ↓
postgresql/ → follow-up tracking
```

## Stack

| Servico | Porta | URL |
|---------|-------|-----|
| N8N | 5678 | http://localhost:5678 |
| EvolutionAPI | 8080 | http://localhost:8080/manager/ |
| PostgreSQL | 5432 | localhost:5432 |
| Redis | 6379 | localhost:6379 |

## Fontes de Conhecimento

|| Fonte | Tipo | Status |
||-------|------|--------|
|| [[LLM-Wiki-Pattern]] | PERMANENT | Pronto — índice do padrão |
|| [[wiki/PROJECTS/Caixa-Rapido/PROSPECCAO-FANATICA]] | LEARNING | Pronto — resumo Jeb Blount |
|| [[wiki/PROJECTS/Caixa-Rapido/DORES-Nicho-Oticas]] | LEARNING | Pronto — dores nicho oticas |

## Workflows N8N

|| Workflow | Funcao | Status |
||----------|--------|--------|
|| [[01-Pesquisa-Inteligente]] | Coletar dados da empresa | Em desenvolvimento |
|| [[02-Analise-Dores]] | Identificar dores + gerar mensagens | Em desenvolvimento |
|| [[03-Mensagem-Envio]] | Enviar via EvolutionAPI | Pendente |
|| [[04-Follow-Up]] | Follow-up 3/7/14 dias | Pendente |

## ICP

- **Regiao:** Minas Gerais
- **Faturamento:** R$ 10k-50k/mes
- **Nichos:** Opticas, bares, restaurantes
- **Dores:** Estagnados, sem presenca digital, nao sabem escalar

## BDR

- **Nome:** William
- **Tom:** Humano, pessoal, nao vendedor
- **Objetivo:** Agendar reuniao, nao vender direto
- **Nao usar:** "agencia", "somos", "empresa Spartana"

## Links

- [[MOC-Vendas-SDR]] — Mapa de vendas
- [[MOC-Tecnologia-IA]] — Stack de automacao
- [[wiki/Prospeccao-Campanha]] — Campanha B2B ativa
