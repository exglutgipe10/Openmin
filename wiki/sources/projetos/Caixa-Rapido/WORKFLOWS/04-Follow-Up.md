---

tipo: project
criado: 2026-04-14
atualizado: 2026-04-14
source_count: 2
tags:
  - aiox
  - workflow
  - n8n
  - postgresql
  - followup
origem: aiox
---

# Workflow 4 — Follow-up Automation

**Funcao:** Gerenciar ciclo de follow-up automatico

```
INPUT: { telefone: string, nome: string, status: "enviado" | "sem_resposta" }
OUTPUT: Proximo envio agendado + registro
```

## LOGICA DE FOLLOW-UP

```
DIA 0  → Primeira mensagem enviada
DIA 3  → Se sem resposta: mensagem 2 (mais curta)
DIA 7  → Se sem resposta: mensagem 3 (urgencia leve)
DIA 14 → Se sem resposta: ultima tentativa + mover para lista inativa
```

## TEMPLATES DE MENSAGEM

### Mensagem 1 (Dia 0) — Apresentacao
```
Oi {{ nome }}! Tudo bem?

Meu nome e William. Vi que a {{ empresa.nome }} esta ha {{ empresa.anos_ativo }} anos em {{ cidade }}.

Trabalho com presenca digital para oticas em MG e percebi que muitas estao crescendo com estrategias simples online.

Posso te enviar um diagnostico gratuito da presenca digital de voces?

Abraço,
William
```

### Mensagem 2 (Dia 3) — Sem pressao
```
Oi {{ nome }}! Tudo bem?

So passando para lembrar do mensagem anterior. 

Sei que voce deve estar com agenda cheia, mas sao apenas 5 minutos.

Querver o que we percebi sobre a {{ empresa.nome }}?

Abraço,
William
```

### Mensagem 3 (Dia 7) — Urgencia leve
```
Oi {{ nome }},

William aqui novamente. So passando para dizer que estou a disposicao.

Caso nao tenha interesse, tudo bem. So quis contribuir com algumas ideias.

Abs,
William
```

### Mensagem 4 (Dia 14) — Ultima tentativa
```
Oi {{ nome }},

William, da Spartana. So passando pela ultima vez.

Se quiser trocar uma ideia sobre presenca digital para oticas, me aciona.

Otherwise, wish you all the best!

William
```

## STATUS DO LEAD

```
enviado        → Primeira mensagem enviada
sem_resposta   → Aguarda follow-up (3 dias)
followup_2     → Segunda mensagem enviada
followup_3     → Terceira mensagem enviada
convertido     → Respondeu / agendeu reuniao
inativo        → Nao respondeu apos 14 dias
```

## Nodes

### Node 1 — Verificar Follow-ups
```
- Tipo: Postgres Select
- Query: SELECT * FROM followups 
         WHERE status IN ('enviado', 'sem_resposta')
         AND proximo_envio <= NOW()
```

### Node 2 — Decisao de Template
```
- Tipo: Code
- Verifica: quantos dias desde ultimo envio
- Seleciona: template correto (1, 2, 3 ou 4)
```

### Node 3 — Sanitizar
```
- Tipo: Code
- Funcao: sanitizar() (mesma do Workflow 3)
```

### Node 4 — Enviar
```
- Tipo: HTTP Request
- POST EvolutionAPI
- Body: { number, text }
```

### Node 5 — Atualizar Status
```
- Tipo: Postgres Update
- Query: UPDATE followups 
         SET status = '{{ novo_status }}',
             ultimo_envio = NOW(),
             proximo_envio = NOW() + INTERVAL '{{ intervalo }} days'
         WHERE telefone = '{{ telefone }}'
```

## Tabela Postgres

```sql
CREATE TABLE followups (
  id SERIAL PRIMARY KEY,
  telefone VARCHAR(20),
  nome VARCHAR(200),
  empresa_nome VARCHAR(200),
  cidade VARCHAR(100),
  status VARCHAR(50),
  ultimo_envio TIMESTAMP,
  proximo_envio TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW()
);
```

## Links
[[LLM-WIKI]]
[[03-Mensagem-Envio]]
[[wiki/questions/prospeccao-fanatica]]