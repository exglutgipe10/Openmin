---
type: concept
title: "LLM Wiki Pattern"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 1
tags: [LLM, wiki, knowledge-base, AI, karpathy, second-brain, notes]
status: stable
---

# LLM Wiki Pattern

> O padrão LLM Wiki é uma metodologia de curadoria de conhecimento onde um agente LLM mantém um grafo de conhecimento estruturado em cima de fontes primárias, operando com separação estrita de responsabilidades entre curador humano e agente.

## Origem

O padrão foi popularizado por [[Andrej Karpathy]] como descrito em sua public-gist ["Making a Second Brain with LLMs"](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). A abordagem inverte a relação tradicional entre humano e notas: em vez do humano organizar suas notas para futura consulta, o agente LLM organiza o conhecimento e o humano-age como curador de fontes.

## Arquitetura do Sistema

### Estrutura de Diretórios

```
raw/              # Fontes primárias imutáveis curadas pelo humano
  attachments/    # Imagens, PDFs, mídia

wiki/             # Grafo de conhecimento mantido pelo agente LLM
  index.md        # Catálogo categorizado de todas as páginas
  log.md          # Registro cronológico append-only
  concepts/       # Ideias, técnicas, frameworks
  entities/       # Pessoas, organizações, projetos, produtos
  sources/        # Uma página por documento ingerido
  questions/      # Perguntas abertas, contradições, unknowns
  daily/          # Notas diárias de sessão

.obsidian/        # Configuração do vault Obsidian
```

### Divisão de Responsabilidades (Regra de Ouro)

| Camada | Quem toca | Regra |
|--------|----------|-------|
| `raw/` | **Humano** | Nunca é editado pelo agente. Fonte da verdade imutável. |
| `wiki/` | **Agente** | Nunca é editado pelo humano. Agente tem ownership completo. |

Se uma fonte está errada, a correção vai na wiki com backlink — não se modifica `raw/`.

## Frontmatter — Schema de Cada Página

Todo arquivo em `wiki/` começa com YAML frontmatter:

```yaml
---
type: concept | entity | source | question
title: "Título legível"
aliases: []              # Nomes alternativos para quick-switcher
date_created: YYYY-MM-DD
date_updated: YYYY-MM-DD
source_count: 0          # Quantas fontes citam esta página
tags: []                 # minúsculas, kebab-case
status: stub | draft | stable
---
```

Para páginas do tipo `source`, adicionais obrigatórios:
- `source_file` — Path relativo em `raw/`
- `source_url` — URL se aplicável
- `author` — Autor(es)
- `date_published` — Data de publicação original
- `date_ingested` — Data de ingestão pelo agente

## Convenções de Nome

- **kebab-case, sem espaços.** `transformer-attention.md`, não `Transformer Attention.md`
- **Substantivos singulares.** `concept`, não `concepts`
- **Sem datas em filenames.** Eventos e releases exempted; datas vivem no frontmatter
- **Links em forma `[[wikilink]]`**, não Markdown links. Obsidian configurado com `useMarkdownLinks: false`
- **Uma conceito por página.** Se uma página cresce demais, dividir e criar backlinks mútuos

## Workflow 1 — INGEST (Ingestão de Fontes)

1. Identificar o target. Se "ingest this" e exatamente um novo arquivo está em `raw/`, usar ele. Se múltiplos, perguntar qual.
2. Ler a fonte completa — PDFs, transcrições, artigos. Sem pular.
3. Criar `wiki/sources/<kebab-title>.md` a partir do template `ingest-source.md`. Preencher TL;DR, key claims (cada um com evidência), entities, concepts, open questions, raw quotes.
4. Tocar 10-15 páginas wiki relacionadas. Se página existe: adicionar backlink + integrar novas claims. Se não existe e a coisa é central: criar stub do template.
5. Atualizar `wiki/index.md` com nova fonte e páginas nuevas.
6. Append em `wiki/log.md` com formato `## [YYYY-MM-DD] ingest | Title`.
7. Reportar: o que foi criado, atualizado, contradições, open questions.

## Workflow 2 — QUERY (Consultas)

1. Search na wiki com Grep — tags, títulos, body.
2. Sintetizar com citações. Responder citando cada claim com `[[wikilinks]]`. Distinguir achados confiantes de inferidos. Flag contradições.
3. Se a resposta é não-trivial e provavelmente será re-perguntada, salvar como nova página em `wiki/questions/` ou conceito estável. Backlink as fontes.
4. Nunca inventar citações. Se wiki não cobre algo, dizer explicitamente — não paper over gaps com conhecimento externo sem marcar `[external]`.

## Workflow 3 — LINT (Manutenção)

Verificar:
- **Orphan pages** — páginas sem backlinks de entrada. Link ou delete.
- **Broken links** — `[[wikilinks]]` para páginas que não existem. Criar stubs ou corrigir.
- **Contradictions** — duas páginas com claims incompatíveis. Flag em `questions/`.
- **Stale claims** — páginas com `date_updated` antigo cujas fontes foram sobrescritas.
- **Missing backlinks** — fonte menciona entity X mas entity X não cita a fonte.
- **Frontmatter drift** — campos obrigatórios faltando, type errado.
- **Index/log drift** — páginas que existem mas não estão no index, ou ingests que nunca foram logados.

## Benefícios do Padrão

1. **Separação clara de responsabilidades** remove a paralisia de "como organizar"
2. **Fontes imutáveis** preservam integridade da informação original
3. **Grafo de conhecimento vivo** que se expande organicamente
4. **Auditoria completa** — cada claim pode ser rastreada até sua fonte
5. **Cross-session persistence** — agente pode continuar de onde parou

## Related concepts

- [[obsidian]] — Ferramenta que implementa o padrão nesta wiki
- [[segundo-cerebro]] — Conceito pai (Tiago Forte)
- [[inteligencia-artificial]] — Tecnologia habilitadora

## Related sources

- [[wiki/sources/anotacoes/dominando-o-obsidian]] — Curso de Obsidian do instrutor Adriano de Marque
- [[wiki/sources/anotacoes/obsidian-ferramenta-ideal-segundo-cerebro]] — Comparação de Obsidian vs. outras ferramentas
- [[wiki/sources/anotacoes/obsidian-bootcamp-growth-advisor]] — Uso do Obsidian no BootCamp Growth Advisor
