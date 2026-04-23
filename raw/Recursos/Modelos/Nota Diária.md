---
tags:
  - diário
data: <% tp.date.now("YYYY-MM-DD") %>
Atualizado: <% tp.date.now("YYYY-MM-DD HH:mm:ss") %>
humor: <% tp.system.prompt("Como está o seu humor hoje?", "triste, chateado, neutro, feliz, empolgado") %>
---

<%*
// 1. Configuração de Navegação e Imagem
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
  { quote: "A mente que se abre a uma nova ideia jamais volta ao seu tamanho original.", author: "Albert Einstein" },
  { quote: "Aquele que domina a si mesmo é mais poderoso do que aquele que domina cidades.", author: "Sêneca" },
  
{ quote: "Sorte é o que acontece quando a preparação encontra a oportunidade.", author: "Sêneca" },
  { quote: "A disciplina é a liberdade. Só o disciplinado é livre.", author: "Eliud Kipchoge" },

{ quote: "O homem que remove montanhas começa carregando pedras pequenas.", author: "Provérbio Chinês" },

{ quote: "Quem tem um 'porquê' enfrenta qualquer 'como'.", author: "Viktor Frankl" },

{ quote: "Não é a carga que o quebra, mas a maneira como você a carrega.", author: "Lou Holtz" },

{ quote: "O que você faz em silêncio coloca você à frente de todos na luz.", author: "Desconhecido" },

{ quote: "A excelência não é um ato, mas um hábito. Nós somos o que fazemos repetidamente.", author: "Aristóteles" },

{ quote: "Se você quer o que poucos têm, deve fazer o que poucos fazem.", author: "Desconhecido" },

{ quote: "Sua vida é um reflexo das suas escolhas. Se você não gosta da sua vida, comece a fazer escolhas melhores.", author: "Desconhecido" },

{ quote: "Se você aceita apenas o melhor, muitas vezes o consegue.", author: "Somerset Maugham" },

{ quote: "O risco mais perigoso de todos é o risco de passar a vida não fazendo o que você quer.", author: "Randy Komisar" },

{ quote: "As condições nunca são perfeitas. O 'agora' é a única ferramenta que você possui.", author: "Desconhecido" },

{ quote: "Você não é o que te aconteceu, você é o que escolhe se tornar.", author: "Carl Jung" },

{ quote: "Onde o foco vai, a energia flui.", author: "Tony Robbins" }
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