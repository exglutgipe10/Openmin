---
type: source
title: "Load LoRA"
source_file: raw/Anotações/Load LoRA.md
date_created: 2025-04-14
date_updated: 2025-04-14
source_count: 0
tags: [comfyui, ia]
status: stable
---

## TL;DR

Node do ComfyUI que carrega arquivos LoRA (Low-Rank Adaptation) para adicionar estilos artísticos, personagens, poses ou roupas ao modelo base sem precisar trocar o checkpoint principal.

## Key Claims

1. **LoRA (Low-Rank Adaptation)**: Método leve e rápido de treinar e aplicar estilos personalizados em modelos de IA como Stable Diffusion.

2. **Aplicações do LoRA**: Estilos artísticos (anime, pintura a óleo, mangá); reconhecimento de personagens específicos; clonagem de rostos, cenários ou estéticas.

3. **Uso no ComfyUI**: Arquivo `.safetensors` ou `.pt` vai em `ComfyUI\models\loras\`. Usa-se o node "Apply LoRA" conectando ao CLIP do CheckpointLoader.

4. **Parâmetros Ajustáveis**: Strength_model (força da influência sobre UNet) e Strength_clip (força sobre CLIP).

5. **Power Lora Loader (rgthree)**: Node avançado que carrega vários LoRAs simultaneamente com pesos diferentes. Permite controle milimétrico sobre quais estilos predominam.

6. **Exemplo de Prompt**: `"mulher guerreira, LoRA: cyberpunk_girl, LoRA strength: 0.7"`.

7. **Múltiplos LoRAs**: Essencial para combinar estilos ou personagens complexos de forma dinâmica sem perder estabilidade da geração.

## Entities

- [[UNet]]
- [[CLIP]]
- [[ComfyUI]]

## Concepts

- [[lora-low-rank-adaptation]]
- [[ai-style-transfer]]
- [[comfyui-nodes]]
- [[model-personalization]]

## Raw Quotes

> "LoRA é uma forma leve de aplicar estilos ou personagens específicos ao seu modelo, sem precisar trocar o Checkpoint principal."

> "Os LoRAs permitem adicionar estilos artísticos, personagens, poses, roupas ou qualquer conceito ao modelo sem a necessidade de re-treinar todo o checkpoint."

> "Power Lora Loader é uma ferramenta robusta para pipelines profissionais."
