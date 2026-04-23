---
nome: 
aliases: 
nasc: 
tel: 
email: 
disc: 
eneagrama: 
Criado: <% tp.date.now("YYYY-MM-DD") %>
Atualizado: <% tp.file.last_modified_date("YYYY-MM-DD HH:mm:ss") %>
---

## Quem é



**Como conheci:**

## Pessoas Relacionadas


## Reuniões

```dataview

TABLE file.data as Data, assunto AS "Assunto"

FROM "Recursos/Chamadas" where contains(file.outlinks, [[<% tp.file.title %>]])

SORT file.data DESC

```


<%*
const root = "Recursos/Pessoas/"
let title = tp.file.title
await tp.file.move(root + "/" + title)
%>