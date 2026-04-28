---
type: source
title: "Processamento"
source_file: "../raw/Anotações/Processamento.md"
source_url:
author:
date_published: 2025-04-14
date_ingested: 2026-04-28
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [anotacoes, comfyui, ia, flux]
status: stable
---

## TL;DR

Anotações sobre o node FluxGuidance no Flux, explicando seu papel como controlador de criatividade da IA. O valor padrão é 1.00 para ignorar prompts negativos. Comparação com o CFG do Stable Diffusion, onde o conceito já é integrado nativamente.

## Key Claims

1. **FluxGuidance Node** — Usado na estrutura do Flux como controlador de criatividade. Quanto maior o número, maior a liberdade criativa da IA; quanto menor, mais o prompt é seguido à risca.
2. **Valor padrão 1.00** — Configuração ideal para que o node ignore o prompt negativo, já que o Flux não precisa dessa funcionalidade.
3. **Comparação com Stable Diffusion** — No SD, o FluxGuidance já está integrado nativamente no Ksampler como opção "CFG", simplificando a configuração.

## Entities

- [[Flux]]
- [[Stable Diffusion]]
- [[FluxGuidance]]

## Concepts

- [[fluxguidance]]
- [[cfg-escala]]
- [[prompt-negativo]]

## Open Questions

- Quais valores de FluxGuidance produzem resultados mais adequados para diferentes estilos de conteúdo?
- Como o FluxGuidance interage com outros parâmetros do workflow?

## Raw Quotes

> "Quanto maior o numero, maior a criatividade da IA terá para realizar a tarefa."
>
> "Quanto menor o numero, mais a IA vai seguir o prompt a risca."
>
> "Ele precisa ficar no 1.00, assim ele ignora o prompt negativo que o Flux não precisa usar."