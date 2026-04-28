---
type: source
title: "Primeiros passos no ComfyUI"
source_file: "../raw/Anotações/Primeiros passos no ComfyUI.md"
source_url:
author:
date_published: 2025-04-25
date_ingested: 2026-04-28
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [anotacoes, comfyui, ia, workflows]
status: stable
---

## TL;DR

Aula introdutória do ComfyUI que desmistifica a interface, explica a lógica de workflows, nodes e modelos, e ensina a resolver erros comuns. Ponto de partida para explorar a plataforma de geração de conteúdo por IA.

## Key Claims

1. **ComfyUI** — Plataforma que integra diversas IAs para gerar imagens, vídeos e modelos 3D. Exemplos: Stable Diffusion, Flux (imagens); Vandoes, Runway, LTX (vídeos); Google Gemini (APIs).
2. **Workflows** — Fluxos de trabalho definidos como arquivos JSON que determinam como uma tarefa é executada. Estrutura básica: Modelo → Inputs → Cemer (componente central) → Outputs.
3. **Nodes** — Blocos funcionais que compõem os Workflows. Nativos marcados com "raposinha"; customizados instalados via Custom Nodes Manager ou GitHub.
4. **Modelos** — Checkpoints, Loras, VAEs usados para tarefas específicas (realismo, anime). Fontes: CivitAI, Hugging Face. Instalação: baixar e colocar nas pastas corretas (ex.: `Models/checkpoints`).
5. **Cemer** — Componente crítico que carrega modelos e inputs no workflow.
6. **Erros comuns** — Nodes faltantes (resolver via Manager ou `git clone`); Import Failed (reinstalar manualmente ou apagar pastas corrompidas).

## Entities

- [[ComfyUI]]
- [[Stable Diffusion]]
- [[Flux]]
- [[CivitAI]]
- [[Hugging Face]]

## Concepts

- [[workflows-comfyui]]
- [[nodes-comfyui]]
- [[modelos-ia]]

## Open Questions

- Quais custom nodes são mais úteis para workflows de marketing e criação de conteúdo?
- Como optimizar performance de renderização no ComfyUI para hardware limitado?

## Raw Quotes

> "A aula visa familiarizar o usuário com a interface, ensinar a estrutura básica de Workflows e prepará-lo para resolver problemas comuns, incentivando a prática e a exploração autônoma."
>
> "Erros Iniciais: Não são críticos (ex.: alertas de Nodes faltantes são comuns e corrigíveis)."