---
type: source
title: "ComfyUI — Interface Gráfica para Geração de Imagens com IA"
date_created: 2025-04-13
date_updated: 2025-05-14
source_count: 0
tags: [ia, comfyui, stable-diffusion, node-based, flux, vae, image-generation]
status: stub
---

## TL;DR

ComfyUI é interface gráfica node-based para geração de imagens com modelos de IA (Stable Diffusion). Explicação no estilo Feynman: blocos interconectados onde cada nó é uma etapa do processo de geração.

## Key Claims

1. **Definição:** Interface gráfica de fluxo (node-based) para geração de imagens com IA — modelo Stable Diffusion
2. **Metáfora:** "Lego modular de IA visual" — você monta peças (funções) e vê como encaixam para criar uma imagem
3. **Analogia:** "Linha de montagem de imagens" — cada máquina (nó) tem função, imagem final sai no fim da esteira
4. **Lógica base:** Modelo Base → Codificação → Processamento → Decodificação → Output
5. **Conexões:** Stable Diffusion, Flux, VAE, modelos base

## Concepts

- [[wiki/concepts/comfyui|ComfyUI]] — interface node-based
- [[wiki/concepts/stable-diffusion|Stable Diffusion]] — modelo base
- [[wiki/concepts/flux|Flux]] — modelo de geração
- [[wiki/concepts/vae|VAE]] — variacional autoencoder

## Notes

- Cada nó representa uma etapa: escolher modelo, inserir prompt, aplicar filtros, ajustar resolução
- Workflows salvos podem ser reutilizados para automatizar criações
- Ideal para quem quer precisão e customização total do processo
- Aplica-se a: imagens realistas, estilizadas, surreais, experimentação com parâmetros (CFG, sampler, resolução)