---
type: source
title: "ComfyUI — Curso e Anotações"
date_created: 2025-04-13
date_updated: 2026-04-22
source_count: 3
tags: [curso, ia, gacao-imagens, stable-diffusion, comfyui, runpod]
status: draft
source_file: raw/1. Projetos/IA/ComfyUI/ComfyUI.md
---

# ComfyUI — Interface Gráfica de Fluxo para IA Generativa

## TL;DR

ComfyUI é uma interface gráfica de fluxo (node-based) para geração de imagens com modelos de IA como Stable Diffusion. Permite controle total do processo de geração através de nós interconectados — cada nó representa uma etapa (modelo, prompt, filtros, resolução, etc.).

## Estrutura do Curso

| Módulo | Conteúdo |
|--------|----------|
| **Módulo 0** | Instalação + plataformas (RunPod, Nordy) |
| **Módulo 1** | Inputs — inserção de dados |
| **Módulo 2** | Samplers — métodos de geração |
| **Módulo 3** | Outputs — salvar imagens |
| **Módulo 4** | Workflows — fluxos completos |
| **Módulo 5** | Extras — recursos avançados |

## Lógica de Fluxo

```
Modelo Base → Codificação → Processamento → Decodificação → Output
```

## Conceitos-Chave

| Conceito | Descrição |
|----------|-----------|
| [[wiki/concepts/codificadores]] | Codificadores de texto/imagem |
| [[wiki/concepts/decodificadores]] | Decodificação latent space → imagem |
| [[wiki/concepts/VAE]] | Variational Autoencoder |
| [[wiki/concepts/UNet]] | Arquitetura de rede neural |
| [[wiki/concepts/CLIP]] | Modelo de linguagem para prompts |
| [[wiki/concepts/Load-Checkpoint]] | Carregamento de modelos |
| [[wiki/concepts/Load-LoRA]] | LoRA para estilização |

## Plataformas de Execução

- **RunPod** — GPU cloud para ComfyUI
- **Nordy** — Alternativa cloud

## Aplicações Práticas

1. Criar imagens realistas ou estilizadas a partir de prompts
2. Ajustar parâmetros detalhados (CFG, sampler, resolução)
3. Experimentar com variações de modelos e filtros
4. Automatizar com workflows salvos

## Concepts

- [[wiki/concepts/MOC-Tecnologia-IA]] — Mapa de tecnologia
- [[wiki/concepts/segundo-cerebro]] — Organização do conhecimento

## Quotes Worth Preserving

> "ComfyUI é como montar uma linha de montagem de imagens: Cada máquina (nó) tem uma função, e a imagem final sai no fim da esteira."
