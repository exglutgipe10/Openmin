---
criado: 2025-04-13T17:33:46-03:00
atualizado: 2025-05-14T17:29:49-03:00
tags:
  - comfyui
  - ia
Atualizado: 2025-05-14T17:29
Criado: 2025-04-13T17:33:46-03:00---

![[Pasted image 20250413174606.png]]
### 📌 **Node: Load Diffusion Model**

**Função:**  
Carrega um modelo **alternativo ao Load Checkpoint**, usado principalmente em **modelos SDXL** ou fluxos mais **avançados/modulares**, onde você quer **mais controle sobre os componentes da IA**.

---
### 🧠 Diferença entre `Load Diffusion Model` e `Load Checkpoint`?

|Load Checkpoint|Load Diffusion Model|
|---|---|
|Mais simples e automático|Mais técnico e modular|
|Carrega tudo de uma vez só|Permite escolher partes (UNet, VAE, CLIP) individualmente|
|Ideal pra iniciantes|Usado em fluxos SDXL ou customizados|

---
### ✅ Quando usar `Load Diffusion Model`?

- Quando está usando **Stable Diffusion XL (SDXL)** e quer configurar os componentes separadamente
- Quando seu fluxo precisa **dividir o CLIP, UNet e VAE** em nodes separados
- Quando quer **testar diferentes versões de UNet, VAE, CLIP** em um mesmo fluxo

---
### 📂 Onde colocar os arquivos?

Os arquivos `.safetensors` ou `.ckpt` vão na mesma pasta:
`ComfyUI\models\checkpoints\`

---

### 🧪 Exemplo de fluxo:
`Load Diffusion Model ↓ CLIP Text Encode → KSampler → VAE Decode → Save Image`

---

### ✨ Resumo pra anotar:

> **Load Diffusion Model** é um node mais técnico que te permite carregar o modelo base (como SDXL) separando os componentes (CLIP, UNet, VAE) para ter mais controle sobre o fluxo.

---
Esse node carrega diretamente o modelo de difusão no formato específico (ex.: .safetensors ou .pth) utilizado por engines como [[Flux]]  
Dentro dele está o [[UNet]], a estrutura principal da IA, responsável por aplicar o processo de denoising nos dados latentes até gerar a imagem final.  
Aqui você pode definir também o tipo de precisão dos pesos (weight_dtype), o que afeta performance e consumo de VRAM.  
Esse node define qual o "esqueleto" matemático será usado para formar a imagem.

## Node: Load Diffusion Model
* Assim como o [[Load Checkpoint]], o Diffusion também funciona como um modelo base, porém apenas para o [[Flux]]. 
* É um modelo mais simples onde não engloba outros modelos como [[CLIP]] e [[VAE]].