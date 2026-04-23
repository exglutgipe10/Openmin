---
criado: 2025-04-14T12:44:17-03:00
atualizado: 2025-04-14T13:25:06-03:00
tags:
  - ComfyUI
  - IA
Atualizado: 2025-04-14T13:25
Criado: 2025-04-14T12:44:17-03:00
---
![[Pasted image 20250414132136.png]]
### 📌 **O que são modelos LoRA?**
**LoRA** significa:  
**Low-Rank Adaptation of Large Language Models**

👉 Mas calma, em resumo simples:
> LoRA é uma forma **leve e rápida** de treinar e aplicar **estilos personalizados** em modelos de IA como o **Stable Diffusion**.

---

### ✅ Pra que serve um LoRA?
Com um modelo LoRA, você consegue:

- Dar um estilo artístico específico (ex: anime, pintura a óleo, mangá)
- Ensinar o modelo a reconhecer um **personagem específico**
- Clonar o **rosto de alguém**, um **cenário**, ou até uma estética (ex: “Cyberpunk Baby”)

---

### 📦 Como usar no ComfyUI?
1. Coloque o arquivo `.safetensors` ou `.pt` do LoRA na pasta:
`ComfyUI\models\loras\`
2. Use o node:
`Apply LoRA`
3. Escolha o modelo LoRA na lista, e conecte ao seu fluxo (geralmente com o CLIP do `CheckpointLoader`)

---

### 🧪 Exemplo:
Prompt:  
`"mulher guerreira, LoRA: cyberpunk_girl, LoRA strength: 0.7"`

Resultado:  
Você ganha uma imagem com o estilo **cyberpunk feminino**, com detalhes que só aquele LoRA sabe fazer.

---
### ✨ Resumo pra anotar:

> **LoRA** é uma forma leve de aplicar **estilos ou personagens específicos** ao seu modelo, sem precisar trocar o Checkpoint principal.

---

Esse node é utilizado para carregar arquivos LoRA (Low-Rank Adaptation), que são módulos de treinamento leve criados sobre o modelo principal.  
Os LoRAs permitem adicionar **estilos artísticos, personagens, poses, roupas ou qualquer conceito** ao modelo sem a necessidade de re-treinar todo o checkpoint.  
É possível ajustar a força da influência do LoRA tanto sobre o UNet (strength_model) quanto sobre o CLIP (strength_clip).  
Ideal para personalizações e entregas sob demanda.

---
### ✅ **Power Lora Loader (rgthree)**

  
Node avançado capaz de carregar **vários LoRAs simultaneamente** e aplicar pesos diferentes para cada um deles.  
Isso permite um controle milimétrico sobre quais estilos ou conceitos vão predominar na renderização final.  
É essencial quando se deseja combinar múltiplos estilos ou personagens complexos de forma dinâmica, sem perder a estabilidade da geração.  
Ferramenta robusta para pipelines profissionais.