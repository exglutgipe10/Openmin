---
tags:
  - ComfyUI
  - IA
criado: 2025-04-13T17:24:50-03:00
atualizado: 2025-04-14T13:28:38-03:00
Atualizado: 2025-04-14T13:28
Criado: 2025-04-13T17:24:50-03:00
---
![[Pasted image 20250413173658.png|400]]

### 📌 **Node: Load Checkpoint**

**Função:**  
Carrega o **modelo principal de geração de imagem** (Stable Diffusion, SDXL, ou versões personalizadas).

---

### 🧠 O que é um Checkpoint?

Um **checkpoint** é um **modelo treinado**, geralmente um arquivo `.safetensors` ou `.ckpt`, que contém todo o "cérebro" da IA responsável por criar as imagens.

Exemplos famosos:

- `v1-5-pruned.safetensors` → Stable Diffusion 1.5
- `realisticVision_v51.safetensors` → modelo realista
- `animePastelDream.safetensors` → estilo anime

---

### ✅ O que esse node faz?
- Ele **carrega** o arquivo do modelo (o `.safetensors`)
- Ele **fornece os componentes necessários** para o resto do fluxo funcionar:
    - CLIP (pra entender o texto)
    - VAE (pra decodificar a imagem)
    - Modelo base (UNet)

---

### 📦 Onde ficam os checkpoints?

Você deve colocar eles aqui:
`ComfyUI\models\checkpoints\`

---

### 🧪 Exemplo de uso:

Você usa:
`Load Checkpoint → CLIP Text Encode → KSampler → VAE Decode → Save Image`

E escolhe, por exemplo:

📂 Modelo: `realisticVision_v51.safetensors`

O resultado será uma imagem com estilo **realista**, porque esse é o estilo do checkpoint carregado.

---

### ✨ Resumo pra anotar:

> **Load Checkpoint** carrega o modelo principal de geração de imagem (como o Stable Diffusion), e fornece tudo o que a IA precisa pra funcionar.

---
Esse node é responsável por carregar um arquivo de checkpoint completo (.safetensors) ou (.ckpt), que contém o modelo de difusão treinado. Dentro desse arquivo podem estar embutidos o [[UNet]], o [[CLIP]] (codificador textual) e o [[VAE]] (decoder visual).  
Esse checkpoint reúne todo o treinamento prévio em bilhões de imagens, contendo o "conhecimento" que a IA vai utilizar para gerar imagens novas a partir de prompts textuais.  
É o ponto de partida obrigatório para iniciar qualquer renderização de imagem.


## Node: Load Checkpoint
- Responsável por carregar toda e qualquer imagem treinada pelo modelo base baixado daquele checkpoint em especifico, os modelos podem ser treinados em diversas coisas e executar uma melhores que outras. Geralmente é o que traz a grande diferença nos resultados da imagem.
- Possui mais modelos em suas configurações e deve ser ligado também em [[CLIP]] e [[VAE]]