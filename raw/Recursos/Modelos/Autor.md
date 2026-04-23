Tag: #escritor 

<%*
  let title = tp.file.title
  if (title.startsWith("Untitled")) {
    title = await tp.system.prompt("Title");
    await tp.file.rename(title);
  } 
  
  tR += ""
%>


Principais Tópicos: 
Twitter: 
Site: 

### Bio Curta


### **Influencias:**

**Pensadores:**

**Filosofias:**

**Livros Preferidos:**
```PROMPT
Quais os 5 livros preferidos de <%* tR += title %>? Os que ele mais cita.
```


**Livros:**

```PROMPT
Quais são os livros de autoria de <%* tR += title %>?
```

```dataview 
Table ("![|100](" + cover + ")") as Capa, total as Páginas, rating as Avaliação 
From "raw/Recursos/Livros" 
WHERE contains(Autor, "<%* tR += title %>") 
```