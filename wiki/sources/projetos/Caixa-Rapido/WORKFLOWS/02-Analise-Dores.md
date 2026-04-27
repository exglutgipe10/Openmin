---

tipo: project
criado: 2026-04-14
atualizado: 2026-04-14
source_count: 1
tags: [aiox, workflow, dores, n8n, sales]
origem: aiox
---

# Workflow 2 — Analise de Dores

**Funcao:** Baseado no nicho, identificar dores comuns e gerar argumentos de venda

```
INPUT: Nome da otica + cidade + nicho (otica)
OUTPUT: Lista de dores + mensagens personalizadas por dor
```

## DORES COMUNS DE OTICAS (documento vivo)

### Dores de Presenca Digital
- Nao aparece no Google quando pessoa pesquisa "otica perto de mim"
- Instagram sem postagens recentes (meses)
- Site desatualizado ou inexistente
- Fotos de produtos nao sao profissionais
- Nao tem Google Business Profile ou abandono

### Dores de Gestao
- Vendedores com desempenhos desiguais
- Sem processo padronizado de atendimento
- Perda de clientes por falta de follow-up
- Agenda desorganizada
- Nao sabe quem e cliente ativo vs inativo

### Dores Financeiras
- Faturamento estagnado ha meses/anos
- Dependencia de clientes recorrentes so
- Nao sabe quanto entra por canal (Google, Instagram, indicacao)
- Margem apertada por nao saber precificar servicos

### Dores de Mercado
- Concorrentes com presenca digital melhor
- Precos praticados por outros sem criterio
- Fornecedores dictando regras
- Tendencia de mercado (lentes inteligentes, etc) passando despercebida

### Dores de Escala
- Nao sabe como pedir indicacoes
- Nao tem programa de fidelidade
- Nao comunica promocoes de forma efetiva
- Dependencia de trafego pago sem saber se funciona

---

## Nodes do Workflow

### Node 1 — Gatilho
```
- Tipo: Webhook
- Input: { nicho: "otica", cidade: "BH" }
```

### Node 2 — Base de Dores
```
- Tipo: Code
- Contem: Array de dores por nicho
- Filtra: dores mais relevantes para o nicho
```

### Node 3 — Gerador de Mensagens
```
- Tipo: Code / AI Agent
- Input: dor + nome da empresa
- Output: 3 opcoes de mensagem personalizada
```

### Node 4 — Output
```
Retorna: [{ dor: string, mensagens: [string] }]
```

---

## Exemplo de saida

```json
{
  "otica": "Otica Sao Benedito - Belo Horizonte",
  "dores": [
    {
      "categoria": "presenca_digital",
      "dor": "Nao aparece no Google",
      "mensagens": [
        "Oi! Vi que a Otica Sao Benedito esta ha 8 anos em BH. Quando pesquisei 'otica bh' no Google, nao encontrei ela nos primeiros resultados. Isso significa que potenciais clientes podem estar encontrandoconcorrentes primeiro. Posso compartilhar como outras oticas na regiao tem conquistado mais visibilidade?",
        "Fala! Percebi que a presenca online da Sao Benedito pode ser otimizada. Quando pesquisei no Google, encontrei concorrentes com muito menos tempo que estao na frente. Isso e uma oportunidade. Bora conversar?"
      ]
    }
  ]
}
```
