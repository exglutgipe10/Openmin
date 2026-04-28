---
type: source
title: "CLIP - Nodes do ComfyUI (CLIP Text Encode, Load CLIP, DualCLIPLoader)"
source_file: "../raw/Anotações/CLIP.md"
source_url: ""
author: ""
date_published: 2025-04-14
date_ingested: 2026-04-28
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [anotacao, clip, comfyui, stable-diffusion, ia, geracao-imagem]
status: draft
---

## Resumo

Anotacoes sobre o CLIP (Contrastive Language-Image Pretraining) da OpenAI e seus nodes no ComfyUI: CLIP Text Encode, Load CLIP e DualCLIPLoader.

## Conceitos Principais

### O que e CLIP?
- **Contrastive Language-Image Pretraining**: Modelo que aprende a relacionar texto e imagem
- Traduz texto em vetores numericos que a IA entende
- O Stable Diffusion usa CLIP para entender prompts

### Para que serve?
1. Transformar textos em vetores (numeros que a IA entende)
2. Comparar uma imagem com um texto e dizer se sao parecidos
3. Ajudar na geracao de imagem

### Nodes ComfyUI

**CLIP Text Encode (Prompt)**: Traduz o texto que voce escreve em linguagem que a IA entende para gerar imagens

**Load CLIP**: Carrega o encoder de texto CLIP junto com o modelo Stable Diffusion. Tambem define tamanho da imagem em modelos como SDXL (ex: 1024x1024)

**DualCLIPLoader**: Carrega dois modelos CLIP simultaneamente para maior controle e flexibilidade na interpretacao do prompt. Ideal para projetos avancados com equilibrio entre diferentes interpretacoes

## Key Claims

- CLIP conecta texto e imagem - "traduz" prompts para que a IA crie a imagem correta
- Em SDXL, CLIP precisa ser carregado separado via Load CLIP
- DualCLIPLoader permite combinar diferentes interpretacoes do prompt para mais fidelidade semantica

## Connections

- [[wiki/sources/LLM-Wiki-Karpathy-Video-Oqt8mvLa5Jg]]
- [[wiki/concepts/segundo-cerebro]]
- [[wiki/concepts/automacoes]]

## Key Sources

- [[wiki/concepts/citizenbot]]