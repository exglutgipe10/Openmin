---
type: source
title: "Template — BlackCamp Dia"
source_file: "raw/Recursos/Modelos/BlackCamp - Dia.md"
author: ""
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [modelos, obsidian-template, blackcamp, execution]
status: draft
---

## TL;DR

Obsidian template for daily execution logging within the BlackCamp program. Simple structure: what was done, what failed, what to improve, and relevant tags. Uses Templater for dynamic day numbering (DD format) and links to next day.

## Template Structure

1. **Frontmatter**: `tags: [execucao]`, dates via Templater
2. **Header**: "BlackCamp — Dia XX" with today's date
3. **Sections**:
   - O que fiz hoje
   - O que falhei
   - O que melhorar
   - Tags relevantes
4. **Next day link**: `[[BlackCamp - Dia XX]]` using Templater padded date

## Template Script (Templater)

```markdown
# BlackCamp — Dia 28 
**Data:** 2026-04-28
```

## Concepts

- [[obsidian-templates|Modelos Obsidian]]
- [[blackcamp|BlackCamp]]
- [[daily-execution|Execução Diária]]
- [[reflection-log|Log de Reflexão]]

## Open Questions

- How to measure improvement across BlackCamp days?
- How to identify patterns in failures across multiple days?