---
tags:
  - livro
Titulo: "{{title}}"
Autor: "{{author}}"
Total: 
Gênero: "{{category}}"
Publicado: "{{publishDate}}"
Status: 
Capa: "{{coverUrl}}"
Nota: 0
Leitura_Inico: 
Leitura_Término: 
Desccrição: "{{description}}"
Criado: <% tp.date.now("YYYY-MM-DD") %>
Atualizado: <% tp.file.last_modified_date("YYYY-MM-DD HH:mm:ss") %>
---
![cover|150]({{coverUrl}})


## 💡 Ideia Principal


## 👤 Para quem é?


## 👀 Como o Livro me Impactou


## 📒 Sumário do {{title}}


## 🔑 Ideias Chave

## ❓Perguntas que o livro responde


## 🤯 Minhas 3 Citações Preferidas


## ✅ Ideias Práticas


## 📖  HIGHLIGHTS
Citações famosas do livro que encapsulam boas ideias ou lições.


## 💭 Reflexões
- Como posso aplicar esses conceitos no meu dia a dia, seja pessoalmente ou profissionalmente?


- O que posso mudar imediatamente na minha rotina ou na forma de pensar, baseado neste aprendizado?

### Assuntos Abordados


### Assuntos Relacionados


Autor:  [[{{author}}]]


**Livros do Autor:**


```dataview 
Table ("![|100](" + cover + ")") as Capa, total as Páginas, rating as Avaliação 
From "raw/Recursos/Livros" 
WHERE contains(Autor, "{{author}}") 
```