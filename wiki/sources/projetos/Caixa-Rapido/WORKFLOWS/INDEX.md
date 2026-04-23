# WorkFlows — Caixa Rapido

**Data:** 2026-04-14
**Versao:** 1.0

---

## INDICE

| Arquivo | Funcao |
|---------|--------|
| 01-Pesquisa-Inteligente.md | Documentacao |
| 01-Pesquisa-Inteligente.json | Workflow N8N (importar) |
| 02-Analise-Dores.md | Dores do nicho + workflow |
| 03-Mensagem-Envio.md | Documentacao |
| 03-Mensagem-Envio.json | Workflow N8N (importar) |
| 04-Follow-Up.md | Documentacao |
| 04-Follow-Up.json | Workflow N8N (importar) |

---

## WEBHOOKS

### Enviar Mensagem
```
POST http://localhost:5678/webhook/enviar-mensagem
Body: {
  "nome": "Maria",
  "telefone": "5519987593720",
  "cidade": "Belo Horizonte",
  "empresa": {
    "nome": "Otica Sao Benedito",
    "anos_ativo": 8,
    "niche": "lentes transitions"
  }
}
```

### Pesquisa Otica
```
POST http://localhost:5678/webhook/pesquisa-otica
Body: {
  "nome": "Otica Sao Benedito",
  "cidade": "Belo Horizonte"
}
```

---

## COMO IMPORTAR NO N8N

1. Abrir N8N (localhost:5678)
2. Workflows → Import from File
3. Selecionar arquivo .json
4. Activar workflow
5. Testar via webhook

---

## DEPENDENCIAS

- EvolutionAPI rodando em localhost:8080
- Instance: `secretaria-v3`
- API Key: `623781956CF5-468A-9AFA-C31DBCF2B073`

---

## Tabela PostgreSQL (Follow-up)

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

---

## STATUS: em desenvolvimento

Workflows 01 e 03 funcionais. 04 em desenvolvimento.
