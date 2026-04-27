# WIKI-LINKER SKILL

**Versão:** 1.0
**Autor:** Spartano AI
**Data:** 2026-04-27

---

## OVERVIEW

Esta skill automatiza o fluxo de **criar notas wiki** a partir de links não-criados encontrados em arquivos raw, e **atualizar os links** na nota original quando a nota wiki é criada.

**Regra central:** Quando um link `[[nome-da-nota]]` é encontrado em um arquivo raw e a nota wiki correspondente não existe, criar a nota wiki E atualizar o link no arquivo original para apontar para a wiki.

---

## WORKFLOW PRINCIPAL

### Quando criar uma nota wiki a partir de um link em raw:

```
1. DETECTAR   → Encontrar link [[Nome da Nota]] em arquivo raw
2. VERIFICAR  → Buscar se wiki/concepts/nome-da-nota.md existe
3. CRIAR      → Se não existe, criar a nota wiki com template
4. ATUALIZAR  → Modificar link no arquivo raw para [[wiki/concepts/nome-da-nota|Title]] — ✅ criado
5. CONFIRMAR  → Adicionar ao log.md e index.md
```

---

## TEMPLATE: NOTA WIKI (CONCEPT)

```markdown
---
type: concept
title: "{TITULO}"
date_created: {DATA_ATUAL}
date_updated: {DATA_ATUAL}
source_count: 1
tags: [{tags}]
status: draft
---

# {TITULO}

## TL;DR

{Definição curta do conceito}

## Definição

{Explicação detalhada}

## Conceitos-Chave

- {Ponto 1}
- {Ponto 2}
- {Ponto 3}

## Conexões no Wiki

- [[wiki/sources/{source}}]] — Fonte original
- [[wiki/concepts/{conceito-relacionado}]] — Conceito relacionado

## Fonte

- [[raw/{caminho-original}]]
```

---

## TEMPLATE: NOTA WIKI (SOURCE/INGEST)

```markdown
---
type: source
title: "{TITULO}"
date_created: {DATA_ORIGINAL}
date_updated: {DATA_ATUAL}
source_file: raw/{caminho}
source_url: ""
author: "{AUTOR}"
date_published: {DATA_PUBLICACAO}
date_ingested: {DATA_ATUAL}
source_count: 1
tags: [{tags}]
status: stable
---

# {TITULO}

## TL;DR

{Resumo em 1-2 frases}

## Conceitos-Chave

| Conceito | Descrição |
|----------|-----------|
| {Nome} | {Descrição} |

## Key Quotes

> "{Quote relevante}"

## Conexões

- [[wiki/concepts/{conceito}]] — Conceito relacionado
- [[wiki/sources/{source}]] — Source relacionado

## Fonte

[[raw/{caminho-original}]]
```

---

## COMO ATUALIZAR LINKS EM ARQUIVOS RAW

### Padrão de link a ser atualizado:

**ANTES (link não criado):**
```markdown
- [[Nome da Nota Que Não Existe]]
```

**DEPOIS (após criar a wiki note):**
```markdown
- [[wiki/concepts/nome-da-nota|Title]] — ✅ criado
```

### Se for um source/ingest:
```markdown
- [[wiki/sources/pasta/arquivo|Title]] — ✅ criado
```

### Se o arquivo original for a fonte direta:
```markdown
- [[Transcrição - BC - Aula 07]] → [[wiki/sources/bootcamp/BC-Aula-07|Transcrição - BC - Aula 07]] — ✅ ingest criado
```

---

## ATUALIZAÇÃO OBRIGATÓRIA DO FRONTMATTER

Quando atualizar um link em arquivo raw:

1. **Atualizar campo `Atualizado` ou `date_updated`:**
   ```yaml
   Atualizado: {DATA_ATUAL}
   # ou
   date_updated: {DATA_ATUAL}
   ```

2. **Formato da data:** `YYYY-MM-DD` ou `YYYY-MM-DDTHH:MM`

---

## FLUXO: QUANDO NOTA NOVA CHEGA NO RAW

### Gatilho: Novo arquivo detectado em `raw/`

```
1. IDENTIFICAR  → Notar novo arquivo em raw/
2. VERIFICAR    → Buscar se existe nota wiki correspondente em wiki/sources/
3. ATUALIZAR    → Se raw é mais novo que wiki:
                  a. Atualizar frontmatter date_updated no wiki
                  b. Verificar se backlinks estão corretos
                  c. Adicionar entrada no log.md
4. LINKAR       → Se raw tem links para conceitos:
                  a. Verificar se conceitos existem na wiki
                  b. Adicionar links faltantes na wiki
```

---

## VERIFICAÇÃO DE LINKS (CHECKPOINT)

Ao editar qualquer arquivo, fazer **antes de salvar**:

- [ ] Link para wiki existe? (verificar com Grep em `wiki/`)
- [ ] Arquivo raw foi atualizado com link correto?
- [ ] Frontmatter `Atualizado:` foi modificado?
- [ ] Entrada foi adicionada no `wiki/log.md`?
- [ ] Índice foi atualizado em `wiki/index.md`?

---

## CASOS ESPECIAIS

### Link para aula/curso (BC - Aula XX)
```
 raw: [[BC - Aula 07 - Visão macro da linha do tempo do projeto]]
 wiki: wiki/sources/bootcamp/BC-Aula-07-Linha-do-Tempo-Projeto.md
```

### Link para transcrição
```
 raw: [[Transcrição - BC - Aula 07]]
 wiki: wiki/sources/bootcamp/BC-Aula-07-Linha-do-Tempo-Projeto.md (aula + transcrição)
```

### Link para checkpoint
```
 raw: [[BC - Checkpoint do Conhecimento 009]]
 wiki: wiki/sources/bootcamp/BC-Checkpoint-009.md (se existir)
```

### Conceitos existentes que não são "não criados":
```
 raw: [[Gestão de Resultados]] → wiki/concepts/Gestao-de-Resultados.md (EXISTE)
 raw: [[Funil Estratégico]] → wiki/concepts/funil-estrategico.md (CRIADO)
```

---

## ANTI-PATTERNS

1. **NÃO criar link sem criar a nota** — Se o link aponta para wiki e a nota não existe, criar primeiro
2. **NÃO deixar link quebrado** — Se não existe e não vai criar, avisar usuário
3. **NÃO esquecer de atualizar frontmatter** — Data de atualização deve refletir a edição
4. **NÃO pular log e index** — Cada nota criada ou atualizada deve ser registrada

---

## COMANDO TRIGGER

Esta skill é **passiva** — é ativada automaticamente quando:

1. Você pede para "criar nota wiki" ou "fazer ingest"
2. Encontra links `[[...]]` em arquivos raw
3. Responde a "atualize os links"

Não tem comando trigger próprio. Ela integra ao fluxo de trabalho do CLAUDE.md.

---

## FLUXO RESUMIDO (CHECKLIST RÁPIDO)

```
□ Link [[Nome]] encontrado em raw/
□ Grep em wiki/ retorna "No files found"
□ Criar wiki/concepts/nome.md com template
□ Editar raw/ → [[wiki/concepts/nome|Title]] — ✅ criado
□ Atualizar frontmatter raw/ (Atualizado: YYYY-MM-DD)
□ Grep → wiki/index.md → adicionar entrada
□ wiki/log.md → adicionar entrada do ingest
□ Daily note → adicionar entrada
```
