---
type: concept
title: "cross-session-protocol"
date_created: 2026-03-26
date_updated: 2026-04-28
source_count: 0
tags: [cross-session, protocol, agent, aprendizados, vault, memoria, meta-learning]
status: stable
links:
  - E:\AI\Spartano\cross-session-protocol
  - C:\Users\cloud\.claude\skills\cross-session-protocol
---

# Cross-Session Protocol (CSP)

**Framework:** AIOX God Mode v4.0 — Agência Spartana
**Versão:** 1.0.0
**Última atualização:** 2026-03-26
**Prioridade:** CRÍTICA (OBRIGATÓRIO)
**Auto-Trigger:** ALWAYS RUN — Antes de qualquer resposta final

---

## Visão Geral

Protocolo obrigatório de fim de sessão para capturar não apenas *o que* foi feito, mas *como* os problemas foram resolvidos, *onde* a fricção surgiu, e *quais padrões* continuam se repetindo.

O objetivo é uma base de conhecimento persistente que torna toda sessão futura mais inteligente aprendendo com cada sessão passada.

---

## Quando Executar

**SEMPRE** execute no fim de qualquer sessão que envolveu:
- Debugging ou correção de problemas não-triviais
- Decisões de arquitetura, schema ou modelo de dados
- Workflows de agentes ou multi-passos
- Comportamento inesperado, falsos positivos ou suposições erradas
- Tradeoffs genuínos entre abordagens concorrentes
- Qualquer caminho para solução que não era óbvio

**Também execute PROATIVAMENTE** (sem esperar ser pedido) se detectar:
- Um erro foi aceito rápido demais sem verificação
- Over-engineering aconteceu
- Escopo escorregou além da intenção original
- Output de agente foi confiado sem cross-check

---

## Protocolo de Captura

### 1. Contexto da Sessão
Qual era o escopo e stack desta sessão?

- Tópico / feature / sistema trabalhado
- Linguagem, framework, ferramentas envolvidas
- Limites de escopo (o que estava dentro e fora)
- Restrições externas (prazos, limites de plataforma, código legacy)

### 2. O que deu ERRADO
Erros, equívocos e modos de falha. Seja específico e honesto.

Para cada:
- O que aconteceu
- Por que aconteceu (causa raiz se conhecida)
- Como foi capturado ou corrigido

**Modos de falha comuns:**
- Falso positivo aceito sem verificar
- Over-engineering / otimização prematura
- Padrão corrigido parcialmente (sintoma, não causa raiz)
- Output de agente confiado sem cross-validação
- Escopo aceito que deveria ter sido recusado

### 3. O que deu CERTO
Boas decisões, práticas eficazes, coisas que economizaram tempo.

Para cada:
- O que foi feito
- Por que funcionou
- Se deve se tornar parte de ritual obrigatório

**Vitórias comuns:**
- Ler antes de editar (sem mutações cegas)
- Build/testes verificados antes de enviar
- Correções sequenciais (uma mudança, verificar, próxima)
- Validação cross-agente

### 4. Onde eu HESITEI
Pontos de tensão, tradeoffs, momentos de dúvida genuína.

Para cada:
- Qual foi a tensão
- O que foi decidido e por quê
- Se ainda está incerto

### 5. Como eu encontrei soluções
A cadeia de raciocínio que desbloqueou cada correção não-trivial.

Para cada:
- O que foi tentado primeiro (e por que falhou)
- Qual sinal finalmente apontou na direção certa
- Qual foi o insight chave

### 6. Padrões cross-sessão
Heurísticas nomeadas ou anti-padrões que recorram através das sessões.

Padrões semente:
- "ship then audit" vs "audit then ship"
- "agent trust without verification"
- "fix symptom vs fix pattern"
- "scope containment"

### 7. Checklist de Ritual Obrigatório

- [ ] Todas as mudanças são intencionais — sem edições acidentais
- [ ] Build/testes passam, ou falha está explicitamente documentada
- [ ] Imports orfãos e código não-usado removido
- [ ] Nenhum TODO aberto sem nota
- [ ] Escopo creep: qualquer coisa adicionada além da intenção original está marcada
- [ ] Validação cross-agente feita (se múltiplos agentes envolvidos)
- [ ] Decisões-chave logadas com raciocínio (não apenas o que, mas por quê)

---

## Dual Storage — Obrigatório

Os aprendizados DEVEM ser salvos em DOIS lugares:

1. **`.claude/feedback_meta-learning.md`** — Histórico global
2. **`E:\AI\Antigravity\Vault\Recursos\Aprendizados\Session-YYYY-MM-DD-HHMM.md`** — Aprendizado no vault

**Formato do filename:** `Session-YYYY-MM-DD-HHMM.md`

---

## Integração com AIOX

O protocolo alimenta:
- **Evy (S-SOVEREIGN)** — decisões estratégicas
- **Orion (A-MASTER)** — orquestração de agentes
- **Atlas (@analyst)** — análise de padrões
- **Banco de conhecimento da Agência**

---

## Autoria

- **Baseado em:** Cross-Session Protocol (OmniCore)
- **Adaptado por:** Evy (S-SOVEREIGN)
- **Data:** 2026-03-26

---

## Arquivos Relacionados

- [[wiki/concepts/spartano-intelligence]] — sistema Spartano
- [[wiki/concepts/meta-learning]] — conceito de meta-aprendizado
- [[wiki/sources/daily/YYYY-MM-DD]] — notas diárias de sessão