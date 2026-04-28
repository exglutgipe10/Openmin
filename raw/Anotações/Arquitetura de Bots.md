---
tags:
  - atendimento
  - automacao
  - conceito
criado: 2025-04-29T10:22:22-03:00
atualizado: 2026-04-27
Atualizado: 2026-04-27
Criado: 2025-04-29T10:22:22-03:00
---

## 💡 Explicação Simplificada

**Arquitetura de Bots** é a forma como as **partes internas de um bot são organizadas e conectadas** para que ele funcione de forma eficiente, inteligente e escalável.

Em vez de pensar só na "carinha que conversa com o usuário", você entende **o que acontece por trás dos bastidores**: quais sistemas estão conectados, o que cada um faz e como os dados circulam.

É como montar um robô com várias engrenagens — cada uma faz uma função específica, e juntas formam o comportamento inteligente.

---
## 🔄 Metáforas & Analogias

- **Teatro de bastidores**: O que o público vê (a conversa) é só a ponta. Atrás, tem o roteirista (IA), o diretor (N8N), o cenário (banco de dados), e o som (API do WhatsApp) — todos coordenados.

- **Corpo humano automatizado**:
    - **Boca** → WhatsApp API (entrada e saída de mensagens)
    - **Cérebro** → N8N (decide o que fazer)
    - **Memória** → Supabase (guarda dados do cliente)
    - **Coração IA** → OpenAI, Gemini, etc. (dão sentido e resposta inteligente)

---
## 🔍 Componentes Típicos de uma Arquitetura de Bot

| Função                  | Ferramenta Exemplo          | O que faz                                                      |
| ----------------------- | --------------------------- | -------------------------------------------------------------- |
| Entrada/Saída           | **API Evolution/ WhatsApp** | Recebe e envia mensagens                                       |
| Automação e Fluxo       | **N8N**                     | Decide o que fazer com cada mensagem, ativa outras ferramentas |
| Inteligência (IA)       | **OpenAI / Dify / Gemini**  | Interpreta texto, gera respostas inteligentes                  |
| Armazenamento de dados  | **Supabase / PostgreSQL**   | Guarda informações do cliente, status da conversa              |
| Hospedagem e Integração | **Railway / Digital Ocean** | Roda tudo em servidores conectados                             |
| Monitoramento e Logs    | **Dify Cloud**              | Mostra histórico e consumo de tokens para ajustes e auditoria  |

---
## 🌉 Conexões

- [[wiki/concepts/bots-whatsapp|Bots de WhatsApp]] — criado
- [[wiki/concepts/automacao-de-atendimento|Automação de Atendimento]] — criado
- [[Citizen Developer]]
- [[wiki/concepts/inteligencia-artificial|Inteligência Artificial]] — criado
- [[wiki/sources/campanhas/N8N-Workflows|N8N]] — ✅ criado 2026-04-27
- [[wiki/concepts/arquitetura|Arquitetura]] — ✅ criado 2026-04-27

---
## 🌟 Resumo

- Arquitetura de bots é o **conjunto organizado de ferramentas e conexões** que faz um bot funcionar de forma automatizada e inteligente.
- Cada parte tem uma função: receber, processar, responder, armazenar, monitorar.
- Entender a arquitetura te torna capaz de **projetar, otimizar e escalar bots reais** — mesmo sem saber programar.