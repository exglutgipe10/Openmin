---
type: source
title: "Load Diffusion Model"
source_file: raw/Anotações/Load Diffusion Model.md
date_created: 2025-04-13
date_updated: 2025-05-14
source_count: 0
tags: [comfyui, ia]
status: stable
---

## TL;DR

Node do ComfyUI que carrega modelos alternativos ao Load Checkpoint, usado principalmente em modelos SDXL ou fluxos mais avançados onde se quer mais controle sobre os componentes separados (UNet, VAE, CLIP).

## Key Claims

1. **Diferença do Load Checkpoint**:
   - Load Checkpoint: Mais simples e automático, carrega tudo de uma vez. Ideal para iniciantes.
   - Load Diffusion Model: Mais técnico e modular, permite escolher componentes individualmente. Usado em SDXL ou fluxos customizados.

2. **Quando Usar**: Modelos Stable Diffusion XL (SDXL); fluxos que dividem CLIP, UNet e VAE em nodes separados; testes de diferentes versões de UNet, VAE, CLIP.

3. **Componentes Modulares**: CLIP (codificador textual), UNet (estrutura principal de denoising), VAE (decoder visual).

4. **Formato**: Arquivos `.safetensors` ou `.pth` vão em `ComfyUI\models\checkpoints\`.

5. **Fluxo de Exemplo**: Load Diffusion Model → CLIP Text Encode → KSampler → VAE Decode → Save Image.

6. **Weight Dtype**: Possibilidade de definir tipo de precisão dos pesos, afetando performance e consumo de VRAM.

7. **Para Flux (Flux.1)**: É um modelo mais simples que não engloba outros modelos como CLIP e VAE.

## Entities

- [[UNet]]
- [[CLIP]]
- [[VAE]]
- [[Flux]]
- [[ComfyUI]]

## Concepts

- [[sdxl]]
- [[diffusion-model]]
- [[comfyui-nodes]]
- [[modular-ai-pipeline]]

## Raw Quotes

> "Load Diffusion Model é um node mais técnico que te permite carregar o modelo base (como SDXL) separando os componentes (CLIP, UNet, VAE) para ter mais controle sobre o fluxo."

> "Dentro dele está o UNet, a estrutura principal da IA, responsável por aplicar o processo de denoising nos dados latentes até gerar a imagem final."
