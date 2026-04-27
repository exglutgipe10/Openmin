# INDEX — WIKI-LINKER

## Skill
**Path:** `.claude/skills/wiki-linker/SKILL.md`
**Versão:** 2.0
**Gatilho:** `/wiki-linker` ou ao criar notas wiki

## Comandos

| Comando | Ação |
|---------|------|
| `/wiki-linker scan` | Escaneia raw/ e lista todos os orphan links |
| `/wiki-linker create <nome>` | Cria nota wiki e atualiza todos os links |
| `/wiki-linker ingest <arquivo>` | Faz ingest de um arquivo raw completo |

## Propósito

Automatizar o fluxo de criar notas wiki a partir de orphan links em arquivos raw, atualizando sempre o link original quando a nota wiki é criada.

## Regra Central

> Quando criar uma nota wiki a partir de link em raw, **SEMPRE** atualizar o link no arquivo original para apontar para a wiki.

## Status

✅ Ativa — Implementada em 2026-04-27
📊 334 orphan links encontrados (91.8% dos links em raw/)

## Prioridades Atuais

1. BC - Ciclo 2 (27 refs)
2. Módulo - Copywriting, Oferta e Produtos (21 refs)
3. Módulo - Construindo o Alicerce (19 refs)
4. Automação de Atendimento (14 refs)
5. Inteligência Artificial (11 refs)
