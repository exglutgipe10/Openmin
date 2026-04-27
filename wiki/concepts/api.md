---
type: concept
title: "API"
date_created: 2026-04-27
date_updated: 2026-04-27
source_count: 1
tags: [api, integracao, automacao, sistemas, desenvolvimento]
status: draft
---

# API

## TL;DR

Uma **API** é um conjunto de **portas e comandos** que um sistema oferece para que outros sistemas possam interagir com ele. No N8N, as APIs permitem pegar dados, enviar informações ou executar ações em outros serviços.

## Conceito

A API diz: "Se quiser saber algo ou me pedir alguma coisa, use estes comandos."

Pense em uma API como o **cardápio de um restaurante**:
- Você (cliente) não entra na cozinha
- Você olha o cardápio (API), faz seu pedido (requisição), e o prato vem pronto (resposta)
- Você sabe o que pode pedir, mas **não precisa saber como é feito por dentro**

## Como Funciona (HTTP)

```
Cliente → Requisição → API → processamento → Resposta → Cliente
```

### Métodos Comuns
- **GET** — buscar dados (ex: consultar informações de um cliente)
- **POST** — enviar dados (ex: criar um novo lead)
- **PUT** — atualizar dados (ex: atualizar status de um pedido)
- **DELETE** — remover dados

### Exemplo Prático
```
GET https://api.exemplo.com/clientes/123
→ Retorna: {"nome": "João", "email": "joao@email.com", "segmento": "vip"}
```

## Aplicações Comuns no Stack Spartano

| Integração | O que faz |
|------------|-----------|
| Gmail API | Enviar e-mails automaticamente |
| Google Sheets API | Inserir/atualizar dados em planilhas |
| Stripe API | Consultar pagamentos e status |
| WhatsApp API | Enviar e receber mensagens |
| N8N HTTP Request | Acessar qualquer API REST |
| Supabase API | Queries no banco de dados |

## API vs Webhook

| Aspecto | API (polling) | Webhook |
|---------|--------------|---------|
| Direção | Cliente pergunta | Servidor avisa |
| Timing | Sob demanda | Em tempo real |
| Uso de recursos | Mais (requisições constantes) | Menos (event-driven) |
| Exemplo | "Me diz o status do pedido" | "Te aviso quando o pedido sair" |

## APIs no N8N

No N8N, o nó **HTTP Request** permite:
- Consultar APIs externas (GET)
- Enviar dados para APIs (POST)
- Autenticar com Bearer tokens, API keys
- Mapear respostas para próximos passos do workflow

## Boas Práticas

1. **Rate limits** — respeite limites de requisições por minuto
2. **Autenticação** — sempre proteja APIs com chaves/tokens
3. **Error handling** — trate erros (4xx, 5xx) nos workflows
4. **Logging** — registre requisições para debug
5. **Versioning** — APIs mudam; use versão específica quando disponível

## Conexões

- [[wiki/concepts/arquitetura]] — APIs são o protocolo de comunicação entre componentes
- [[wiki/concepts/webhook]] — webhooks são o complemento event-driven das APIs
- [[wiki/concepts/stack]] — APIs conectam as peças do stack
- [[wiki/concepts/integracao]] — API é o mecanismo primário de integração
- [[wiki/concepts/automacoes]] — automações dependem de APIs
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N usa APIs para integrar sistemas

## Fonte

- [[raw/Anotações/API (Interface de Programação de Aplicações)]] — Fonte primária

## Backlinks

- [[wiki/concepts/arquitetura]] — API é o protocolo de comunicação entre componentes
- [[wiki/concepts/webhook]] — webhooks complementam APIs em tempo real
- [[wiki/sources/campanhas/N8N-Workflows]] — N8N usa APIs para integrar sistemas