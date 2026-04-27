---

tipo: project
criado: 2026-04-14
atualizado: 2026-04-14
source_count: 2
tags: [aiox, workflow, n8n, evolutionapi, whatsapp]
origem: aiox
links: [[LLM-WIKI]], [[04-Follow-Up]]
---

# Workflow 3 — Mensagem + Envio (EvolutionAPI)

**Funcao:** Gerar mensagem personalizada e enviar via WhatsApp

```
INPUT: { nome: string, telefone: string, cidade: string, dor: string, empresa: object }
OUTPUT: Mensagem enviada + registro em planilha
```

## ATENCAO: SEM ACENTOS

```
REGRAS OBRIGATORIAS:
1. Toda mensagem deve passar pela funcao sanitizar()
2. Substituir: ã->a, õ->o, ç->c, é->e, á->a, etc
3. NUNCA enviar mensagem com caracteres especiais para o WhatsApp
```

## Nodes

### Node 1 — Gatilho (Webhook)
```
- Tipo: Webhook
- POST /enviar-mensagem
- Body: { nome, telefone, cidade, empresa: {...} }
```

### Node 2 — Sanitizar
```
- Tipo: Code
- Funcao: Remove acentos e caracteres especiais
```

### Node 3 — Gerar Mensagem
```
- Tipo: Code
- Template: Texto personalizado baseado nos dados
```

### Node 4 — Enviar EvolutionAPI
```
- Tipo: HTTP Request
- POST http://localhost:8080/message/sendText/secretaria-v3
- Body: { 
    "number": "{{ telefone }}",
    "text": "{{ mensagem_sanitizada }}"
  }
- Headers: { "apikey": "623781956CF5-468A-9AFA-C31DBCF2B073" }
```

### Node 5 — Registrar
```
- Tipo: Postgres Insert
- Tabela: mensagens_enviadas
- Campos: data, telefone, nome, mensagem, status
```

### Node 6 — Output
```
Retorna: { status: "enviada", messageId: "xxx" }
```

## Template de Mensagem

```
Prezado {{ nome }},

Tudo bem? Meu nome e William.

Pesquisei sobre a {{ empresa.nome }} aqui em {{ cidade }} e fiquei impressionado com o trabalho de voces.

Vi que voces trabalham com {{ empresa.niche || 'lentes e armações' }} ha {{ empresa.anos_ativo }} anos. Esse tempo de mercado mostra a confianca que os clientes depos n.

O que percebi: muitas oticas em BH estao crescendo no digital este ano. Algumas estrategias que funcionam:

- Aparecer no Google quando cliente pesquisa "otica perto de mim"
- Instagram com conteudo constante
- Google Business otimizado

Eu trabalho diretamente com oticas em MG ha algum tempo. Posso dar uma olhada rapida na presenca digital de voces e te passar insights gratuitos.

Tem 5 minutos para uma conversa curta essa semana?

Abraço,
William
```

## Funcao Sanitizar (JavaScript)

```javascript
function sanitizar(texto) {
  const map = {
    'ã': 'a', 'á': 'a', 'à': 'a', 'â': 'a',
    'é': 'e', 'ê': 'e', 'è': 'e',
    'í': 'i', 'ì': 'i', 'î': 'i',
    'õ': 'o', 'ó': 'o', 'ò': 'o', 'ô': 'o',
    'ú': 'u', 'ù': 'u', 'û': 'u',
    'ç': 'c', 'ñ': 'n',
    'Ã': 'A', 'Á': 'A', 'À': 'A', 'Â': 'A',
    'É': 'E', 'Ê': 'E', 'È': 'E',
    'Í': 'I', 'Ì': 'I', 'Î': 'I',
    'Õ': 'O', 'Ó': 'O', 'Ò': 'O', 'Ô': 'O',
    'Ú': 'U', 'Ù': 'U', 'Û': 'U',
    'Ç': 'C', 'Ñ': 'N'
  };
  return texto.replace(/[ãáàâéêèíìîõóòôúùûçñÃÁÀÂÉÊÈÍÌÎÕÓÒÔÚÙÛÇÑ]/g, m => map[m]);
}
```

## Teste

```bash
curl -X POST http://localhost:5678/webhook/enviar-mensagem \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Maria",
    "telefone": "5519987593720",
    "cidade": "Belo Horizonte",
    "empresa": {
      "nome": "Otica Sao Benedito",
      "anos_ativo": 8,
      "niche": "lentes transitions"
    }
  }'
```
