---
tags:
  - ComfyUI
  - IA
criado: 2025-04-14T12:05:24-03:00
atualizado: 2025-04-14T12:37:07-03:00
Atualizado: 2025-04-14T12:37
Criado: 2025-04-14T12:05:24-03:00
---
![[Pasted image 20250414121210.png]]

### 📌 **Node: CLIP Text Encode (Prompt)**

**Função:**  
Traduz o texto que você escreve (prompt) em uma linguagem que a IA entende para gerar imagens.

**Exemplo de uso:**  
Texto: `"um gato astronauta flutuando no espaço"`  
Esse node converte essa frase em vetores que serão usados para criar a imagem correspondente.

---

✨ **Resumo rápido:**

> Converte sua descrição em algo que a IA pode usar para criar a imagem desejada.


---
![[Pasted image 20250414121708.png]]
## 📌 **Node: Load CLIP **

**Função:**  
Esse node **carrega o encoder de texto ([[CLIP]])** que será usado junto com o modelo [[Stable Diffusion]].  
Ele também **define o tamanho da imagem que será gerada** em alguns modelos (ex: SDXL).

---

**Exemplo de uso:**  
Em modelos como **SDXL**, o `CLIP` (geralmente aparece como `CLIP Vision`) precisa ser carregado separado. Ele é ligado ao `KSampler` e `Text Encode`, e define o formato de entrada, como 1024x1024.

---

✨ **Resumo rápido:**

> Esse node carrega o componente de texto do modelo e às vezes define o **tamanho da imagem** para a IA gerar.



---

![[Pasted image 20250414123326.png]]
## Node: DualCLIPLoader

O DualCLIPLoader permite carregar **dois modelos CLIP** simultaneamente, geralmente utilizados para gerar mais controle e flexibilidade sobre a interpretação do prompt textual.  
O [[CLIP]] é o componente que transforma o texto digitado em vetores matemáticos que guiam a IA durante a criação da imagem.  
Carregar dois CLIPs pode melhorar a fidelidade semântica ou combinar estilos distintos, ideal para projetos mais avançados onde se deseja um equilíbrio entre diferentes interpretações do prompt.

