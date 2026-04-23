
> Planejamento da semana com tarefas agrupadas por status

## 🔴 Atrasadas

```dataview
task
from "Tarefas"
where !completed and due < date(today)
sort due asc
```
## 🟡 Hoje

```dataview
task
from "Tarefas"
where !completed and date(due) = date(today)
sort file.name
```
## 🟢 Amanhã

```dataview
task
from "Tarefas"
where !completed and date(due) = date(today) + dur(1 day)
sort file.name
```

## 🔵 Essa Semana

```dataview
task
from "Tarefas"
where !completed and date(due) >= date(today) and date(due) <= date(today) + dur(7 days)
sort due asc
```
## ⚪ Sem Data

```dataview
task
from "Tarefas"
where !completed and !due
sort file.name
```