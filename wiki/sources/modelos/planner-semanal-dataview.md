---
type: source
title: "Template — Planner Semanal (Dataview)"
source_file: "raw/Recursos/Modelos/📋 Planner Semanal.md"
author: ""
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [modelos, obsidian-template, weekly-planning, dataview]
status: draft
---

## TL;DR

A Dataview-powered weekly planner that auto-queries tasks from a `Tarefas` folder and groups them by status: Overdue (🔴), Today (🟡), Tomorrow (🟢), This Week (🔵), and No Date (⚪). No manual entry—tasks are pulled dynamically from tagged task files.

## Template Structure

1. **Section: 🔴 Atrasadas**: Dataview query for incomplete overdue tasks, sorted by due date ascending
2. **Section: 🟡 Hoje**: Dataview query for tasks due today, sorted by file name
3. **Section: 🟢 Amanhã**: Dataview query for tasks due tomorrow
4. **Section: 🔵 Essa Semana**: Dataview query for tasks due within 7 days, sorted by due date
5. **Section: ⚪ Sem Data**: Dataview query for tasks with no due date

## Dataview Queries

```dataview
task
from "Tarefas"
where !completed and due < date(today)
sort due asc
```

## Concepts

- [[obsidian-templates|Modelos Obsidian]]
- [[dataview|Dataview]]
- [[task-management|Gestão de Tarefas]]
- [[dynamic-query|Consulta Dinâmica]]

## Open Questions

- How to avoid information overload with many tasks?
- How to ensure tasks are properly tagged for Dataview queries?