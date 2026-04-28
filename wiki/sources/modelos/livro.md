---
type: source
title: "Template — Livro"
source_file: "raw/Recursos/Modelos/Livro.md"
author: ""
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [modelos, obsidian-template, book-notes]
status: draft
---

## TL;DR

Comprehensive Obsidian template for documenting a book read. Uses Templater for dynamic dates, includes cover image, structured sections for main idea, target audience, personal impact, summary, key ideas, answers to questions, favorite quotes, practical ideas, highlights, reflections, and a Dataview query for related books by the same author.

## Template Structure

1. **Frontmatter**: tags, Titulo, Autor, Total (pages), Gênero, Published, Status, Capa (coverUrl), Nota (rating), dates, Descrição
2. **Cover image**: `![cover|150]({{coverUrl}})`
3. **Sections**:
   - 💡 Ideia Principal
   - 👤 Para quem é?
   - 👀 Como o Livro me Impactou
   - 📒 Sumário
   - 🔑 Ideias Chave
   - ❓ Perguntas que o livro responde
   - 🤯 Minhas 3 Citações Preferidas
   - ✅ Ideias Práticas
   - 📖 HIGHLIGHTS
   - 💭 Reflexões
4. **Backmatter**: Author link + Dataview query for same-author books

## Template Variables

`{{title}}`, `{{author}}`, `{{category}}`, `{{publishDate}}`, `{{coverUrl}}`, `{{description}}`

## Concepts

- [[obsidian-templates|Modelos Obsidian]]
- [[book-notes|Notas de Livro]]
- [[reading-tracking|Tracking de Leitura]]
- [[dataview|Dataview]]

## Open Questions

- How to structure highlights without losing context?
- How to connect book insights to daily actions?