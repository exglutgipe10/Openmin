---
tags:
  - diário
data: '<% tp.date.now("YYYY-MM-DD") %>'
Atualizado: '<% tp.date.now("YYYY-MM-DD HH:mm:ss") %>'
humor: 
---

<%*
// 1. Configuração de Navegação e Imagem
const tpYesterday = tp.date.now("YYYY-MM-DD", -1);
const tpTomorrow = tp.date.now("YYYY-MM-DD", 1);
const today = new Date();
const seed = today.getFullYear() * 10000 + (today.getMonth() + 1) * 100 + today.getDate();

const quotes = [
  { quote: "Conhece-te a ti mesmo e conhecerás o universo e os deuses.", author: "Sócrates" },
  { quote: "A mente que se abre a uma nova ideia jamais volta ao seu tamanho original.", author: "Albert Einstein" },
  { quote: "O que fazemos em vida ecoa na eternidade.", author: "Marco Aurélio" },
  { quote: "Você não nasceu pra sobreviver. Você nasceu pra conquistar.", author: "Márcio Marçal" }
];

const phrase = quotes[seed % quotes.length];
const image = `https://picsum.photos/seed/${seed}/1000/400`;

// 2. Renderização Visual
tR += `<< [[${tpYesterday}|⬅️ Ontem]] | [[${tpTomorrow}|Amanhã ➡️]] >>\n\n`;
tR += `![Inspiração do dia](${image})\n\n`;
tR += `> [!quote] ${phrase.quote}\n`;
tR += `> — **${phrase.author}**\n`;

// 3. Processamento do Humor (via Prompt)
const humor = await tp.system.prompt("Como está o seu humor hoje?", "Neutro, Feliz, Empolgado, Triste, Chateado");
const currentFile = tp.config.target_file;

if (humor) {
    await app.fileManager.processFrontMatter(currentFile, (fm) => {
        fm["humor"] = humor;
    });
}
%>

---
## ✍️ Reflexões / Insights


---
## 🔔 Notas importantes


---
## 💊 Pílulas do Poder


---
## ✅ Tarefas do Dia

```tasks
not done
due today
sort by due
```

🧠 Tarefas Atrasadas

```
not done
due before today
sort by due
```

⏳ Tarefas de Amanhã

```
not done
due tomorrow
sort by due
```
🛸 Tarefas Futuras

```
not done
due after tomorrow
sort by due
```