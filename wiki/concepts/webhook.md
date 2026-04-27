---

type: concept
title: "Webhook"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 4
tags: [webhook, automacao, evento, api, integracao]
status: draft

---

# Webhook

## TL;DR

Um **webhook** é um **sinal automático** enviado de um sistema para outro quando algo acontece. Em vez de um app ficar "perguntando" se algo mudou, o webhook **avisa instantaneamente** quando um evento ocorre. No N8N, é o gatilho que inicia workflows.

## Conceito

Webhook = **campainha inteligente** que só toca quando algo relevante acontece.

Imagine esperar uma encomenda:
- **Polling (tradicional):** ficar olhando a porta a cada 5 minutos — ineficiente
- **Webhook (event-driven):** o entregador toca a campainha quando chega — instantâneo

## Webhook vs API (Polling)

| Aspecto | Webhook | API Polling |
|---------|---------|------------|
| Direção | O servidor empurra | O cliente puxa |
| Timing | Em tempo real | Sob demanda |
| Eficiência | Alta (1 requisição por evento) | Baixa (requisições constantes) |
| Custo | Menor | Maior |
| Complexidade | Mais simples | Mais complexo |

## Como Funciona

```
1. Evento acontece (ex: pagamento aprovado)
2. Sistema de origem envia HTTP POST para URL do webhook
3. Webhook recebe os dados (JSON payload)
4. N8N (ou outro destino) processa e executa ações
```

### Payload Exemplo (Stripe)
```json
{
  "event": "payment_succeeded",
  "data": {
    "amount": 3000,
    "currency": "brl",
    "customer_email": "joao@email.com"
  }
}
```

## Aplicações Comuns

| Gatilho | Ação no N8N |
|---------|------------|
| Formulário preenchido | Criar lead no CRM, enviar e-mail de boas-vindas |
| Pagamento aprovado | Atualizar status, enviar confirmação, liberar acesso |
| Novo lead no RD Station | Iniciar sequência de nurturing |
| Commit no GitHub | Trigger deploy, notificar time |
| Evento no Notion | Sincronizar com base de dados |

## Webhook no N8N

1. **Trigger Webhook** — N8N gera uma URL única
2. **Sistemas externos** POSTam dados para essa URL
3. **Workflow inicia** — N8N processa e executa próximos nós
4. **Resposta** — N8N pode retornar confirmação para o origem

### Tipos de Webhook no N8N
- **Webhook (app)** — público, sem autenticação
- **Webhook (trigger)** — espera formato específico
- **Respond to Webhook** — retorna dados para o chamador

## Segurança

- **Assinatura HMAC** — valida que a requisição veio do sistema esperado
- **IP whitelisting** — aceitar apenas IPs confiáveis
- **Autenticação Bearer** — proteger a URL do webhook
- **Rate limiting** — evitar abuse do endpoint

## Conexões

- [[wiki/concepts/api]] — webhooks são uma forma específica de API (event-driven)
- [[wiki/concepts/integracao]] — webhooks são mecanismo de integração em tempo real
- [[wiki/concepts/automacoes]] — webhooks gatilham automações
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N usa webhooks como triggers
- [[wiki/sources/projetos/Caixa-Rapido]] — webhooks no workflow de prospecção

## Fonte

- [[raw/Anotações/Webhook]] — Fonte primária

## Backlinks

- [[wiki/concepts/api]] — webhooks são API event-driven
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N usa webhooks como trigger primário
- [[wiki/sources/projetos/Caixa-Rapido]] — webhooks no workflow de prospecção