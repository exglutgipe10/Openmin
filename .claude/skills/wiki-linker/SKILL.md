# WIKI-LINKER SKILL

**Versão:** 2.0
**Autor:** Spartano AI
**Data:** 2026-04-27
**Tipo:** Passive + Active Commands

---

## OVERVIEW

Skill para **criar notas wiki** a partir de links não-criados encontrados em arquivos raw, e **atualizar os links** na nota original quando a nota wiki é criada.

**Regra central:** Quando um link `[[nome-da-nota]]` é encontrado em um arquivo raw e a nota wiki correspondente não existe, criar a nota wiki E atualizar o link no arquivo original para apontar para a wiki.

---

## COMMANDS

### `/wiki-linker scan`
**O que faz:** Escaneia todos os arquivos raw em `raw/Anotações/` e encontra todos os links `[[...]]` que ainda não existem na wiki.

**Output:**
```
## Links NÃO CRIADOS na wiki

Total: XX orphan links encontrados

Prioridade Alta:
1. [[Nome]] — XX refs — Principais arquivos: file1.md, file2.md
2. [[Nome]] — XX refs — ...
```

### `/wiki-linker create <nome-da-nota>`
**O que faz:** Cria a nota wiki e atualiza todos os links nos arquivos raw.

**Fluxo:**
1. Grep em wiki/ para verificar se existe
2. Se não existe, criar `wiki/concepts/nome.md` ou `wiki/sources/...`
3. Grep em raw/ para encontrar todos os arquivos que linkam para ela
4. Atualizar cada arquivo raw com `[[wiki/path/nota|Title]] — ✅ criado`
5. Atualizar frontmatter `Atualizado: YYYY-MM-DD`
6. Adicionar ao log.md
7. Adicionar ao index.md

### `/wiki-linker ingest <arquivo raw>`
**O que faz:** Faz o ingest completo de um arquivo raw como source na wiki.

**Fluxo:**
1. Ler o arquivo raw completo
2. Criar `wiki/sources/...` com template de source
3. Atualizar links internos do arquivo raw
4. Atualizar frontmatter
5. Adicionar ao log.md e index.md

---

## WORKFLOW PRINCIPAL

### Quando criar uma nota wiki a partir de um link em raw:

```
1. DETECTAR   → Encontrar link [[Nome da Nota]] em arquivo raw
2. VERIFICAR  → Buscar se wiki/concepts/nome-da-nota.md existe (Grep)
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

### Módulos do Bootcamp
```
 raw: [[Módulo - Construindo o Alicerce]]
 wiki: wiki/sources/bootcamp/modulo-construindo-o-alicerce.md
```

### Ciclo do Bootcamp
```
 raw: [[BC - Ciclo 2]]
 wiki: wiki/sources/bootcamp/BC-Ciclo-2.md
```

---

## TOP LINKS NÃO CRIADOS (por volume de refs)

| Prioridade | Link | Refs | Categoria |
|------------|------|------|----------|
| 1 | [[BC - Ciclo 2]] | 27 | source |
| 2 | [[Módulo - Copywriting, Oferta e Produtos]] | 21 | source |
| 3 | [[Módulo - Construindo o Alicerce]] | 19 | source |
| 4 | [[Automação de Atendimento]] | 14 | concept |
| 5 | [[Inteligência Artificial]] | 11 | concept |
| 6 | [[BC - Live 4. Jornada do Consumidor]] | 9 | source |
| 7 | [[Modulo - Geração de Resultados]] | 8 | source |
| 8 | [[Modulo - Fluxo de Atendimento]] | 8 | source |
| 9 | [[Funil de Vendas]] | 8 | concept |
| 10 | [[Os 8 Pilares de um produto perfeito]] | 8 | concept |

---

## ANTI-PATTERNS

1. **NÃO criar link sem criar a nota** — Se o link aponta para wiki e a nota não existe, criar primeiro
2. **NÃO deixar link quebrado** — Se não existe e não vai criar, avisar usuário
3. **NÃO esquecer de atualizar frontmatter** — Data de atualização deve refletir a edição
4. **NÃO pular log e index** — Cada nota criada ou atualizada deve ser registrada
5. **NÃO fazer ingest sem ler o arquivo completo** — Ler todo o conteúdo antes de resumir

---

## FLUXO RESUMIDO (CHECKLIST RÁPIDO)

```
□ Link [[Nome]] encontrado em raw/
□ Grep em wiki/ retorna "No files found"
□ Criar wiki/concepts/nome.md com template
□ Grep em raw/ para encontrar todos os refs
□ Para cada arquivo: Editar raw/ → [[wiki/concepts/nome|Title]] — ✅ criado
□ Atualizar frontmatter raw/ (Atualizado: YYYY-MM-DD)
□ Adicionar ao wiki/log.md
□ Adicionar ao wiki/index.md
□ Adicionar à daily note
```
