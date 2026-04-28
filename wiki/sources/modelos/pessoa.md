---
type: source
title: "Template — Pessoa / Contato"
source_file: "raw/Recursos/Modelos/Pessoa.md"
author: ""
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [modelos, obsidian-template, person, contact]
status: draft
---

## TL;DR

Obsidian template for documenting a person/contact with personal details, biography, meeting history, and automatic file management via Templater (auto-moves to `Recursos/Pessoas/`). Includes a Dataview query that surfaces meeting history from the Chamadas folder.

## Template Structure

1. **Frontmatter**: `nome, aliases, nasc, tel, email, disc, eneagrama` + Templater dates
2. **Who is this person**: Biography section
3. **How I met them**: Context for the relationship
4. **Pessoas Relacionadas**: Related people section
5. **Reuniões**: Dataview query showing date and subject from Chamadas folder filtered by links to this person
6. **Auto-move script**: Templater moves file to `Recursos/Pessoas/` on creation

## Template Script (Templater)

```markdown
<%*
const root = "Recursos/Pessoas/"
let title = tp.file.title
await tp.file.move(root + "/" + title)
%>
```

## Concepts

- [[obsidian-templates|Modelos Obsidian]]
- [[contact-management|Gestão de Contatos]]
- [[relationship-tracking|Tracking de Relacionamentos]]
- [[dataview|Dataview]]

## Open Questions

- How to maintain contact info accuracy over time?
- How to distinguish professional vs personal relationships?