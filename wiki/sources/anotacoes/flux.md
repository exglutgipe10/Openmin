---
type: source
title: "Flux"
aliases: [Flux.1, Flux AI, Black Forest Labs]
date_created: 2025-04-13
date_updated: 2025-04-13
source_count: 0
tags: [ia, geracao-imagem, comfyui, flux]
status: draft
source_file: raw/Anotações/Flux.md
---

## TL;DR

Flux é um modelo de geração de imagens por IA da Black Forest Labs (agosto 2024), considerado o modelo open-source mais avançado, competindo com DALL-E e Midjourney. Opera com 12 bilhões de parâmetros, entende linguagem natural sem tags, gera mãos com boa qualidade e texto legível.

## Key Claims

- **Flux.1** é o modelo de geração de imagens mais avançado open-source, desenvolvido pela **Black Forest Labs** e lançado em agosto de 2024.
- **Destaque na aderência aos prompts**: permite criar imagens complexas com maior precisão. Entende linguagem natural, **eliminando a necessidade de tags específicas**.
- **Taxa de acerto alta na geração de mãos** — históricamente um desafio para IAs de geração de imagem.
- Gera **texto com boa clareza** e interpreta prompts em vários idiomas, incluindo português.
- Opera com **12 bilhões de parâmetros** — o que melhora significativamente a qualidade das imagens geradas.
- **Requer hardware robusto** — idealmente pelo menos 8GB de VRAM.
- Instalação via **Forge** (ambiente que facilita o uso do Flux).
- Variantes: **Flux.1 D** (mais pesado, 1024x1024) e **Flux.1 S** (1024x1024).

## Entities

- [[ComfyUI]] — Ambiente de uso do Flux
- [[Decodificadores]] — VAE/Decodificadores usados com Flux
- [[Modelos Base]] — Modelos foundation

## Concepts

- [[wiki/concepts/geracao-imagem-ia]] — Geração de imagem por IA
- [[wiki/concepts/llm-wiki-pattern]] — Padrão de conhecimento (semelhante ao do estudo)

## Open Questions

- Como o Flux se compara ao Midjourney e DALL-E em benchmarks específicos de qualidade?
- Quais são as melhores práticas de prompting para Flux?
