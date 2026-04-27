---

type: concept
title: "Cross-Session Protocol (CSP)"
date_created: 2026-04-20
date_updated: 2026-04-22
source_count: 4
tags: [protocol, memory, cross-session, vault, process]
status: stable

---

# Cross-Session Protocol (CSP)

## Daily Notes — Execução Global

**A CADA FINALIZAÇÃO DE RESPOSTA**, atualizar a nota diária em `wiki/sources/daily/YYYY-MM-DD.md`.

Se o arquivo não existir, criar com este schema:

```yaml
---
type: source
title: "Daily YYYY-MM-DD"
date_created: YYYY-MM-DD
date_updated: YYYY-MM-DD
source_count: 0
tags: [daily]
status: draft
---

## Resumo da Sessão

## Decisões Tomadas

## Pendências

## Notas Importantes
```

**Formato de append a cada resposta:**

```markdown
## HH:MM — Resposta
- **Contexto:** [resumo do que foi discutido]
- **Ações:** [o que foi feito]
- **Próximo passo:** [o que falta]
```

## Context Level — Busca Inicial

**SEMPRE** verificar `wiki/sources/daily/` primeiro ao iniciar contexto:

1. Verificar `wiki/sources/daily/YYYY-MM-DD.md` (hoje)
2. Verificar `wiki/sources/daily/` (últimos 3 dias para contexto)
3. Ler `wiki/index.md` (catálogo)
4. Ler `wiki/log.md` (registro de ações)
5. Ler `wiki/concepts/cross-session-protocol.md` (este arquivo)

## Início de Sessão

**SEMPRE** fazer nesta ordem:

1. Ler `SCHEMA.md` (convenções do vault)
2. Ler `index.md` (catálogo — identificar notas relevantes)
3. Ler `log.md` (registro de ações anteriores)
4. Verificar `feedback_meta-learning.md` (memória cross-session)

O vault segue o [[wiki/concepts/llm-wiki-pattern]] — compiled knowledge, não storage. Isso significa que o agente deve ler, integrar e manter as notas, não apenas recuperar.

## Durante a Sessão

- Decisões não-óbvias → documentar com raciocínio
- Erros → registrar o que não funcionou e por quê
- TODOs abertos → criar nota se não existir
- Scope creep → flagar imediatamente

## Encerramento de Sessão (CSP Block)

Ao encerrar sessão complexa, gerar bloco para `feedback_meta-learning.md`:

```markdown
## Sessão YYYY-MM-DD HH:MM
**Tarefa:** [o que foi pedido]
**Decisões:** [escolhas não-óbvias e porquê]
**Padrões identificados:** "nome-do-padrão" — [descrição]
**Erros:** [o que não funcionou e por quê]
**Próxima sessão:** [o que deve ser lido primeiro]
```

## Checklist Encerramento

- [ ] Daily note atualizada
- [ ] Todas as mudanças são intencionais
- [ ] Build/testes passando (ou falha documentada)
- [ ] Imports órfãos e código não-usado removidos
- [ ] TODOs abertos têm nota
- [ ] Scope creep flagado se houver
- [ ] Decisões-chave logadas com raciocínio

## Fluxo de Memória

```text
Resposta → wiki/sources/daily/YYYY-MM-DD.md (append)
Sessão N → feedback_meta-learning.md → Sessão N+1 (lê no start)
                                      → vault (index/log/daily)
```

## Regras de Ouro

- **Deletar = confirmar antes, sempre.** Mesmo com 99% de certeza. Qualquer arquivo duvidoso = perguntar.
- Arquivos `Claude_*` → NÃO mexer (AIOX cria)
- Arquivos `claude_*` → NÃO mexer (AIOX escreve)
- **Lixeira:** mover para `Lixo/` antes de deletar — review junto com usuário
- **Daily first:** qualquer contexto novo começa em `wiki/sources/daily/`
