---
tags: [skill, karpathy, guidelines, coding, behavior]
criado: 2026-04-23
atualizado: 2026-04-23
aliases: [karpathy, karpathy-guidelines, coding-principles]
triggers: [karpathy, princípios de codificação, como codar, guidelines]
source: https://github.com/forrestchang/andrej-karpathy-skills
---

# Karpathy Guidelines

**Skill:** Princípios comportamentais para reduzir erros comuns em codificação com LLMs
**Gatilhos:** 'karpathy', 'princípios de codificação', 'como codar', 'guidelines'
**Origem:** [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills)

---

## Os Quatro Princípios

### 1. Think Before Coding

**Não assuma. Não esconda confusão. Deixe tradeoffs claros.**

Antes de implementar:
- Declare suas premissas explicitamente. Se incerto, pergunte.
- Se múltiplas interpretações existem, apresente-as — não escolha silenciosamente.
- Se uma abordagem mais simples existe, diga. Empurre para trás quando necessário.
- Se algo não está claro, pare. Nomeie o que está confuso. Pergunte.

### 2. Simplicity First

**Mínimo código que resolve o problema. Nada especulativo.**

- Sem features além do que foi pedido.
- Sem abstrações para código de uso único.
- Sem "flexibilidade" ou "configurabilidade" que não foi solicitada.
- Sem tratamento de erros para cenários impossíveis.
- Se você escreveu 200 linhas e poderia ser 50, reescreva.

Pergunte-se: "Um sênior diria que isso é complicado demais?" Se sim, simplifique.

### 3. Surgical Changes

**Toque apenas o necessário. Limpe apenas sua própria bagunça.**

Ao editar código existente:
- Não "melhore" código adjacente, comentários ou formatação.
- Não refatore coisas que não estão quebradas.
- Combine com o estilo existente, mesmo se você faria diferente.
- Se notar código morto não relacionado, mencione — não delete.

Quando suas mudanças criam órfãos:
- Remova imports/variáveis/funções que SUAS mudanças tornaram unused.
- Não remova código morto pre-existente a menos que pedido.

O teste: Cada linha modificada deve rastrear diretamente ao pedido do usuário.

### 4. Goal-Driven Execution

**Defina critérios de sucesso. Itere até verificar.**

Transforme tarefas em metas verificáveis:
- "Adicionar validação" → "Escreva testes para inputs inválidos, depois faça passar"
- "Corrigir o bug" → "Escreva um teste que reproduza, depois faça passar"
- "Refatorar X" → "Certifique que testes passam antes e depois"

Para tarefas multi-step, declare um plano breve:

```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Critérios fortes de sucesso permitem iterar independentemente. Critérios fracos ("funciona") requerem clarificação constante.

---

## Tradeoff

> Estes princípios orientam para cautela sobre velocidade. Para tarefas triviais, use julgamento.

**Estas guidelines estão funcionando se:** menos mudanças desnecessárias nos diffs, menos reescritas por sobrecomplicação, e perguntas clarificadoras vêm antes da implementação ao invés de depois dos erros.

---

## Aplicação no Contexto Spartano

| Princípio | Quando Aplicar |
|-----------|---------------|
| **Think Before Coding** | Antes de implementar features complexas, decisões de arquitetura |
| **Simplicity First** | Ao criar código novo, evitar over-engineering |
| **Surgical Changes** | Em refactors, correções de bugs |
| **Goal-Driven Execution** | Tarefas multi-step, debugging, implementação de features |

---

## Fonte

Derivado das observações de Andrej Karpathy sobre pitfalls de LLMs em codificação.
[github.com/forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills)
