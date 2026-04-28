---
type: source
title: "Template — Nota Diária"
source_file: "raw/Recursos/Modelos/Nota Diária.md"
author: ""
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [modelos, obsidian-template, daily-note]
status: draft
---

## TL;DR

Obsidian template for daily notes with automatic navigation, inspirational quotes via Picsum Photos seed, and task management via Tasks plugin queries. Uses Templater plugin for dynamic date generation and frontmatter.

## Template Structure

1. **Frontmatter**: `tags: [diário]`, `data`, `Atualizado`, `humor` (via prompt)
2. **Navigation**: Links to yesterday and tomorrow via Templater date syntax
3. **Quote block**: Picsum image seeded by date + philosopher/author quote
4. **Sections**:
   - 📚 O que estudei hoje
   - ✍️ Reflexões / Insights
   - 🔁 O que podia ter feito melhor?
   - 🔔 Lembretes importantes
   - ✅ Tarefas do Dia (Tasks plugin: due today)
   - 🧠 Tarefas Atrasadas (Tasks plugin: due before today)
   - ⏳ Tarefas de Amanhã (Tasks plugin: due tomorrow)
   - 🛸 Tarefas Futuras (Tasks plugin: due after tomorrow)
5. **Auto-move**: Templater script moves file to `Diário/` folder on creation

## Entities

- [[Márcio Marçal]] (quotes source)
- [[Sócrates]]
- [[Albert Einstein]]

## Concepts

- [[obsidian-templates|Modelos Obsidian]]
- [[daily-note-system|Sistema de Nota Diária]]
- [[tasks-plugin|Plugin Tasks]]
- [[templater|Templater]]

## Raw Quotes

> "Conhece-te a ti mesmo e conhecerás o universo e os deuses." — Sócrates

> "A mente que se abre a uma nova ideia jamais volta ao seu tamanho original." — Albert Einstein

> "Você não nasceu pra sobreviver. Você nasceu pra conquistar." — Márcio Marçal