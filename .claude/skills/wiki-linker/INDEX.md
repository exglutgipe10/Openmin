# INDEX — WIKI-LINKER

## Skill
**Path:** `.claude/skills/wiki-linker/SKILL.md`
**Gatilho:** Passiva (acionada ao criar notas wiki ou encontrar links não-criados)
**Versão:** 1.0

## Propósito

Automatizar o fluxo de criar notas wiki a partir de links não-criados em arquivos raw, atualizando sempre o link original quando a nota wiki é criada.

## Regra Central

> Quando criar uma nota wiki a partir de link em raw, **SEMPRE** atualizar o link no arquivo original para apontar para a wiki.

## Workflow

```
DETECTAR → VERIFICAR → CRIAR → ATUALIZAR → CONFIRMAR
```

## Arquivos

- `SKILL.md` — Template e instruções completas
- `.claude/skills/wiki-linker/` — Diretório da skill

## Gatilhos de Execução

| Situação | Ação |
|----------|------|
| Link `[[...]]` não existe na wiki | Criar nota wiki + atualizar link |
| Novo arquivo em `raw/` | Verificar se wiki source existe, atualizar se necessário |
| Pedido de "ingest" | Criar source wiki + atualizar link em raw |
| Editing de arquivo raw com links | Verificar se todos os links existem na wiki |

## Status

✅ Ativa — Implementada em 2026-04-27
