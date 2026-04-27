---

type: concept
title: "Integração"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 5
tags: [integracao, conexao, sistemas, api, automacao]
status: draft

---

# Integração

## TL;DR

**Integração** é conectar sistemas, ferramentas e dados para que trabalhem juntos de forma automática. Uma boa integração elimina retrabalho manual e cria fluxos contínuos entre plataformas.

## Conceito

Integração é a **cola entre sistemas**. Sem integração, cada ferramenta é um silo isolado. Com integração, dados fluem automaticamente e processos são contínuos.

### Exemplo: Stack Spartano Integrado

```
Lead entra no formulário
       ↓
Webhook dispara N8N
       ↓
N8N consulta dados no Supabase
       ↓
Envia mensagem WhatsApp via Evolution API
       ↓
Registra interação no CRM
       ↓
Lead aparece no pipeline de vendas
```

Tudo conectado, sem entrada manual.

## Tipos de Integração

### 1. API-to-API
- Dois sistemas se comunicam via APIs REST
- Ex: N8N consulta CRM via API, atualiza planilha Google Sheets

### 2. Webhook-based
- Sistema A envia eventos para Sistema B via webhook
- Ex: Stripe notifica N8N quando pagamento é aprovado

### 3. Middleware/Hub
- Plataforma central (N8N, Zapier, Make) conecta múltiplos sistemas
- Ex: N8N conecta WhatsApp + CRM + Google Sheets + E-mail

### 4. Database-to-Database
- Sincronização direta entre bancos de dados
- Ex: Supabase ↔ PostgreSQL via connection string

### 5. File-based
- Integração via arquivos (CSV, JSON, XML)
- Ex: Importar planilha manualmente, processamento batch

## Níveis de Integração

| Nível | Descrição | Exemplo |
|-------|-----------|---------|
| **1 - Manual** | Sem integração, trabalho manual | Copiar dados de um lugar para outro |
| **2 - Semiautomática** | Alguma automação, mas com intervenção humana | Importar CSV, revisar antes de enviar |
| **3 - Automática (event-driven)** | Webhook ou trigger automático | Pagamento aprova → e-mail enviado |
| **4 - Automática (bidirecional)** | Sincronização nos dois sentidos | CRM atualiza planilha e vice-versa |
| **5 - Orquestração completa** | Workflow complexo com múltiplos pontos de decisão | Funil completo automatizado |

## Integração na Agência Spartana

**Stack Integrado:**
- Evolution API ↔ N8N (mensagens WhatsApp)
- N8N ↔ Supabase (dados e histórico)
- N8N ↔ Claude (análise e geração de conteúdo)
- Supabase ↔ Obsidian (backups de conhecimento)

**Benefícios:**
- Dados centralizados
- Menos retrabalho manual
- Escalabilidade sem aumento de equipe
- Visibilidade em tempo real

## Desafios de Integração

1. **Autenticação** — cada sistema tem seu método (OAuth, API Key, JWT)
2. **Rate limits** — respeitar limites de requisições
3. **Formatos diferentes** — transformar dados entre sistemas
4. **Latência** — delays entre sistemas podem causar inconsistências
5. **Manutenção** — APIs mudam, webhooks param de funcionar

## Boas Práticas

- Documente a arquitetura de integração
- Use monitoramento e alertas para falhas
- Teste com dados de produção (ou use sandbox)
- Tenha fallback manual quando automação falha
- Versione integrações quando mudar APIs

## Conexões

- [[wiki/concepts/api]] — APIs são o mecanismo técnico de integração
- [[wiki/concepts/webhook]] — webhooks são integração event-driven
- [[wiki/concepts/stack]] — stack é o conjunto de sistemas integrados
- [[wiki/concepts/automacoes]] — automações são o resultado da integração
- [[wiki/concepts/arquitetura]] — arquitetura define como sistemas se conectam
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N como hub de integração

## Backlinks

- [[wiki/concepts/automacoes]] — automações dependem de integrações funcionando
- [[wiki/concepts/stack]] — stack é o conjunto de sistemas integrados
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N é o hub de integração Spartano