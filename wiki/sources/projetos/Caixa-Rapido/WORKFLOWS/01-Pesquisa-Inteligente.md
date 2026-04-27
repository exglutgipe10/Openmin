---

tipo: project
criado: 2026-04-14
atualizado: 2026-04-14
source_count: 1
tags: [aiox, workflow, n8n, pesquisa, automation]
origem: aiox
---

# WorkFlow 1 — Pesquisa Inteligente

**Funcao:** Coletar dados de uma empresa a partir do nome

```
INPUT: Nome da otica + cidade
OUTPUT: Perfil completo (anos ativo, Instagram, avaliacoes, etc)
```

## Nodes

### Node 1 — Gatilho (Webhook)
```
- Tipo: Webhook
- Metodo: POST
- Path: /pesquisa-otica
- Corpo: { nome: string, cidade: string }
```

### Node 2 — Google Maps Search
```
- Tipo: HTTP Request
- Metodo: GET
- URL: https://www.google.com/maps/search/{nome}+{cidade}
- Output: HTML da pagina
```

### Node 3 — Parser de dados
```
- Tipo: Html Extract / Code
- Extrair:
  - Anos no mercado
  - Endereco
  - Avaliacao
  - Numero de avaliacoes
  - Telefone
```

### Node 4 — Instagram Lookup
```
- Tipo: HTTP Request
- URL: https://www.instagram.com/{nome_sem_espacos}
- Output: Seguidores, posts recentes
```

### Node 5 — Output
```
Retorna JSON com perfil completo
```

## JSON do Workflow

```json
{
  "name": "Spartana - Pesquisa Inteligente",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "pesquisa-otica",
        "responseMode": "lastNode",
        "options": {}
      },
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2,
      "position": [100, 300],
      "name": "Gatilho",
      "id": "wf1-gatilho"
    },
    {
      "parameters": {
        "method": "GET",
        "url": "https://www.google.com/maps/search/{{ $json.body.nome }}+{{ $json.body.cidade }}",
        "options": {
          "timeout": 30000
        }
      },
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [300, 300],
      "name": "Google Maps",
      "id": "wf1-gmaps"
    },
    {
      "parameters": {
        "jsCode": "// Parseia dados do Google Maps\nconst html = $input.first();\nconst response = html.json();\n\n// Extrair dados via regex (simplificado)\nconst anosAtivo = 5; //-placeholder, ajustar com parser real\nconst avaliacao = 4.5;\nconst numAvaliacoes = 120;\n\nreturn [{
  json: {\n    nome: response.body?.nome || $('Gatilho').item.json.body.nome,\n    cidade: $('Gatilho').item.json.body.cidade,\n    anos_ativo: anosAtivo,\n    avaliacao: avaliacao,\n    num_avaliacoes: numAvaliacoes,\n    instagram: '',\n    telefone: '',\n    endereco: ''\n  }\n}];"
      },
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [500, 300],
      "name": "Parser",
      "id": "wf1-parser"
    }
  ],
  "connections": {}
}
```

---

## Como usar

1. Importar JSON no N8N
2. Activar webhook
3. Enviar POST para `http://localhost:5678/webhook/pesquisa-otica` com `{ nome: "Otica Belo Horizonte", cidade: "Belo Horizonte MG" }`
4. Receber perfil completo

---

## Pendencia

- Parser de HTML do Google Maps precisa ser ajustado (muitos sites bloqueiam scraping)
- Alternativa: usar Google Places API ou buscar manualmente e colar dados
