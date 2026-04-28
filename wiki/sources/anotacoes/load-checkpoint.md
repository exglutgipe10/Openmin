---
type: source
title: "Load Checkpoint"
source_file: raw/Anotações/Load Checkpoint.md
date_created: 2025-04-13
date_updated: 2025-04-14
source_count: 0
tags: [comfyui, ia]
status: stable
---

## TL;DR

Node do ComfyUI que carrega o modelo principal de geração de imagem (Stable Diffusion, SDXL). Fornece CLIP, VAE e UNet necessários para o fluxo de geração de imagens.

## Key Claims

1. **Checkpoint**: Arquivo `.safetensors` ou `.ckpt` contendo o "cérebro" da IA responsável por criar imagens. Contém UNet, CLIP e VAE embutidos.

2. **Exemplos de Checkpoints**: v1-5-pruned.safetensors (SD 1.5), realisticVision_v51.safetensors (realista), animePastelDream.safetensors (anime).

3. **Componentes Fornecidos**: CLIP (entender texto), VAE (decodificar imagem), Modelo base (UNet).

4. **Localização**: Arquivos em `ComfyUI\models\checkpoints\`.

5. **Fluxo de Exemplo**: Load Checkpoint → CLIP Text Encode → KSampler → VAE Decode → Save Image.

6. **Diferença do Load Diffusion Model**: Load Checkpoint é mais simples e automático; Load Diffusion Model é mais técnico e modular.

7. **Checkpoint Reune Treinamento**: Contém o "conhecimento" de bilhões de imagens para gerar imagens novas a partir de prompts.

8. **Ponto de Partida Obrigatório**: É o nó inicial para qualquer renderização de imagem no ComfyUI.

## Entities

- [[UNet]]
- [[CLIP]]
- [[VAE]]
- [[ComfyUI]]

## Concepts

- [[stable-diffusion]]
- [[checkpoint-model]]
- [[comfyui-nodes]]
- [[text-to-image]]

## Raw Quotes

> "Load Checkpoint carrega o modelo principal de geração de imagem (como o Stable Diffusion), e fornece tudo o que a AI precisa pra funcionar."

> "Esse checkpoint reúne todo o treinamento prévio em bilhões de imagens, contendo o 'conhecimento' que a AI vai utilizar para gerar imagens novas a partir de prompts textuais."
