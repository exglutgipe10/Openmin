---
criado: 2025-04-14T12:10:03-03:00
atualizado: 2025-04-14T12:13:33-03:00
tags:
  - ComfyUI
  - IA
Atualizado: 2025-04-14T12:13
Criado: 2025-04-14T12:10:03-03:00
---

![[Pasted image 20250414121327.png]]
## NODE: Load VAE

  
O VAE (Variational AutoEncoder) é responsável por fazer a **decodificação final** da imagem.  
Depois que o UNet gera uma representação latente da imagem, o VAE converte essa informação matemática para um arquivo de imagem real com cores, luz e textura.  
Alterações no VAE impactam diretamente na nitidez, brilho, saturação e qualidade geral da imagem. É nele que detalhes finais de cor e iluminação são aplicados.

Eles precisam ser de acordo com o modelo inicial selecionado de SD ou Flux

## 🌉 Conexões

- [[wiki/concepts/llm-wiki-pattern]] — Padrões de construção de conhecimento com LLMs
- [[Codificadores]] — Codecs e codificadores (par complementar)
- [[UNet]] — Arquitetura de rede neural para geração de imagens
- [[Modelos Base]] — Modelos foundation para IA generativa