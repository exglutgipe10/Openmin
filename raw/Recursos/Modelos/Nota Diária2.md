---
tags:
  - diário
data: <% tp.date.now("YYYY-MM-DD") %>
Atualizado: <% tp.file.last_modified_date("YYYY-MM-DD HH:mm:ss") %>
humor: <% tp.system.prompt("Como está o seu humor hoje?", "triste, chateado, neutro, feliz, empolgado") %>
---

<%*
const tpYesterday = tp.date.now("YYYY-MM-DD", -1);
const tpTomorrow = tp.date.now("YYYY-MM-DD", 1);

const today = new Date();
const seed = today.getFullYear() * 10000 + (today.getMonth() + 1) * 100 + today.getDate();

const quotes = [
  { quote: "Conhece-te a ti mesmo e conhecerás o universo e os deuses.", author: "Sócrates" },
  { quote: "Nada é permanente, exceto a mudança.", author: "Heráclito" },
  { quote: "Você deve ser a mudança que deseja ver no mundo.", author: "Mahatma Gandhi" },
  { quote: "Você não nasceu pra sobreviver. Você nasceu pra conquistar.", author: "Márcio Marçal" },
  { quote: "Você não vai vencer o mundo enquanto estiver perdendo pra si mesmo.", author: "Márcio Marçal" },
  { quote: "A vida não te dá o que você quer, ela te dá o que você exige.", author: "Márcio Marçal" },
  { quote: "Ou você vence as suas desculpas, ou elas vencem sua história.", author: "Márcio Marçal" },
  { quote: "Se você não decidir quem vai ser, o mundo decide por você.", author: "Márcio Marçal" },
  { quote: "Você não vai se sentir pronto. Você vai se tornar pronto agindo.", author: "Márcio Marçal" },
  { quote: "O medo grita, mas a coragem sussurra: vai mesmo assim.", author: "Márcio Marçal" },
  { quote: "Não é sobre motivação. É sobre identidade.", author: "Márcio Marçal" },
  { quote: "Você não é seu passado. É sua decisão sobre o que vem agora.", author: "Márcio Marçal" },
  { quote: "Foco não é dizer 'sim'. É aprender a dizer 'não'.", author: "Márcio Marçal" },
  { quote: "A vida vai testar se você quer mesmo ou se era só empolgação.", author: "Márcio Marçal" },
  { quote: "Seu resultado é o reflexo direto do seu nível de consciência.", author: "Márcio Marçal" },
  { quote: "Apenas faça o que precisa ser feito e tudo se transformará.", author: "Márcio Marçal" },
  { quote: "A mente que se abre a uma nova ideia jamais volta ao seu tamanho original.", author: "Albert Einstein" }
];

const phrase = quotes[seed % quotes.length];

// ✅ Aqui está a URL 100% certa agora:
const image = `https://picsum.photos/seed/${seed}/1000/400`;

tR += `<< [[${tpYesterday}]] | [[${tpTomorrow}]] >>\n\n`;
tR += `![Inspiração do dia](${image})\n\n`;
tR += `> [!quote] ${phrase.quote}\n`;
tR += `> — ${phrase.author}\n`;
%>

---
## 📚 O que estudei hoje

---
## ✍️ Reflexões / Insights


---
## 🔁 O que podia ter feito melhor?


---
## 🔔 Lembretes importantes


---
## ✅ Tarefas do Dia

```tasks
not done
due today
sort by due
````

## 🧠 Tarefas Atrasadas

```
not done
due before today
sort by due
```

## ⏳ Tarefas de Amanhã

```
not done
due tomorrow
sort by due
```

## 🛸 Tarefas Futuras

```
not done
due after tomorrow
sort by due
```

<%* 
// 4. Automação de Pasta (Move para a pasta Diário)
const root = "Diário";
if (!app.vault.getAbstractFileByPath(root)) { 
await app.vault.createFolder(root); 
} 
let title = tp.file.title;
if (!tp.file.path.startsWith(root)) {
await tp.file.move(root + "/" + title); 
} 
%>