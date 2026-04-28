---

tipo: project
criado: 2026-04-14
atualizado: 2026-04-14
source_count: 4
tags: [aiox, documentation, stack, n8n, evolutionapi, notebooklm]
origem: aiox
---

# LLM Wiki — Caixa Rapido

**Versao:** 1.0
**Data:** 2026-04-14
**Status:** Ativo

---

## O QUE E ESTE SISTEMA

Sistema de prospeccao automatizada para vender sites para oticas em MG.
USA: N8N + EvolutionAPI + NotebookLM + PostgreSQL

---

## STACK

| Servico | Porta | URL |
|---------|-------|-----|
| N8N | 5678 | http://localhost:5678 |
| EvolutionAPI | 8080 | http://localhost:8080/manager/ |
| PostgreSQL | 5432 | localhost:5432 |
| Redis | 6379 | localhost:6379 |

---

## EVOLUTION API

- Instance: `secretaria-v3`
- API Key: `623781956CF5-468A-9AFA-C31DBCF2B073`
- WhatsApp: Conectado

**REGRA CRITICA:** Sempre sanitizar mensagens (remover acentos) antes de enviar via WhatsApp.

---

## WORKFLOWS

### 01-Pesquisa-Inteligente
**Funcao:** Coletar dados de uma empresa
**Input:** Nome + Cidade
**Output:** Perfil completo (anos ativo, Instagram, avaliacoes)

### 02-Analise-Dores
**Funcao:** Identificar dores do nicho oticas
**Input:** Nicho (otica)
**Output:** Lista de dores + argumentos de venda

### 03-Mensagem-Envio
**Funcao:** Gerar mensagem personalizada + enviar WhatsApp
**Input:** { nome, telefone, cidade, empresa }
**Output:** Mensagem enviada via EvolutionAPI
**Webhook:** POST /webhook/enviar-mensagem

### 04-Follow-Up
**Funcao:** Follow-up automatico 3/7/14 dias
**Input:** Lead pendente
**Output:** Proxima mensagem agendada

---

## TEMPLATE DE MENSAGEM

```
Oi {nome}! Tudo bem?

Meu nome e William.

Pesquisei sobre a {empresa.nome} aqui em {cidade} e fiquei impressionado com o trabalho de voces.

Vi que trabalham com {empresa.niche} ha {empresa.anos_ativo} anos. Esse tempo de mercado mostra a confianca que os clientes depositam.

O que percebi: muitas oticas em {cidade} estao crescendo no digital este ano.

Trabalho diretamente com oticas em MG ha algum tempo. Posso te enviar um diagnostico gratuito da presenca digital de voces?

Tem 5 minutos para uma conversa rapida essa semana?

Abraco,
William
```

**ATENCAO:** Sanitizar TODA mensagem antes de enviar (remover acentos).

---

## ICP (Ideal Customer Profile)

- **Regiao:** Minas Gerais
- **Faturamento:** R$ 10k-50k/mês
- **Nichos:** Opticas, bares, restaurantes
- **Dores:** Estagnados, sem presenca digital, nao sabem escalar

---

## BDR

- **Nome:** William
- **Tom:** Humano, pessoal, nao vendedor
- **Objetivo:** Agendar reuniao, nao vender direto
- **Nao usar:** "agencia", "somos", "empresa Spartana"

---

## DORES DO NICHO OTICAS

1. **Presenca Digital:** Nao aparece no Google, Instagram parado, site desatualizado
2. **Gestao:** Vendedores desiguais, sem follow-up, agenda desorganizada
3. **Financeiro:** Faturamento estagnado, sem saber precificar
4. **Escala:** Nao sabe pedir referencias, sem programa fidelidade

---

## CONCORRENCIA (o que fazem)

- Postando Instagram 3-5x/semana
- Google Business otimizado
- Site moderno com catalogo
- Trafego pago no Google
- Pedindo reviews no Google

---

## PROPOSTA DE VALOR

1. **Presenca Digital Completa** — Google, Instagram, site
2. **Otimizacao** — para aparecer nas buscas
3. **Gestao** — manter atualizado para o cliente
4. **Resultados** — cliente sabe o que funciona
5. **Upsell** — manutencao mensal, analises, estrategias

---

## PRECOS

- **Basico:** Site + Google Business — R$ 500 (avulso)
- **Medio:** Manutencao mensal — R$ 200/mes
- **Premium:** Gestao completa digital — R$ 500/mes
- **Plus:** Trafego pago + gestao — R$ 800/mes

---

## METRICAS

- Meta: Vender 1-2 sites ate 20/04/2026
- Follow-up: 3 dias, 7 dias, 14 dias
- Lei da Substituicao: cada venda = novo lead no funil

---

## PROSPECCAO FANATICA (Jeb Blount)

### 3 Leis
1. **Necessidade:** Quanto mais desesperado (funil vazio), menor chance de fechar
2. **30 Dias:** Prospeccao hoje = resultados em 90 dias
3. **Substituicao:** Cada negocio fechado = repor funil imediatamente

### Gestao de Tempo
- **Horas de Ouro:** 9h-11h — exclusivamente prospeccao
- **Horas de Platina:** Pesquisas, organizacao, CRM

### 3 Ps que Travam
1. Procrastinacao
2. Perfeccionismo
3. Paralisia de Analise

### Tecnica de Reversao (RDO)
1. **Ancorar** — Concordar com o cliente
2. **Romper** — Afirmacao inesperada
3. **Pedir** — Pedido direto e simples

---

## ARQUIVOS DO SISTEMA

| Arquivo | Descricao |
|---------|-----------|
| 01-Pesquisa-Inteligente.json | Workflow N8N |
| 03-Mensagem-Envio.json | Workflow N8N |
| 04-Follow-Up.json | Workflow N8N |
| DORES-Nicho-Oticas.md | Documento de dores |
| PROSPECCAO-FANATICA.md | Resumo do livro Jeb Blount |
| WORKFLOWS/INDEX.md | Indice de workflows |

---

## NOTBOOKLM NOTBOOKS

| Notebook | ID | Uso |
|----------|-----|-----|
| Carisma | 4e91fd3e-abab-4d57-8719-87dc268c24f3 | Sales, prospeccao |
| Prospeccao - Romulo | bae999fa-5708-485d-8de0-f31b07f1283f | Metodos Romulo |
| Setor Optico Brasileiro | 0db2d2e3-1582-4de9-9eb9-1c7ab9dcbbde | Industria oticas |
| Caixa Rapido | 26bebde6-2a4a-4fa4-b49f-cd8c29107510 | Prospeccao atual |

---

## COMO USAR ESTE SISTEMA

1. **Receber lead** (nome + telefone + cidade)
2. **Pesquisar** via NotebookLM (industria, dores, concorrentes)
3. **Gerar mensagem** personalizada com base em pesquisa
4. **Enviar** via EvolutionAPI (LEMBRAR DE SANITIZAR)
5. **Registrar** em planilha
6. **Follow-up** automatico em 3/7/14 dias
7. **Repor** funil com novo leadapos cada venda

---

## REGRAS DE OURO

1. NOTA: mensagens para cliente = SEM ACENTOS (EvolutionAPI nao suporta UTF-8)
2. William = pessoa real, nao "agencia"
3. Objetivo = agendar reuniao, nao vender
4. follow-up = sempre fazer (3/7/14 dias)
5. Pesquisar ANTES de enviar mensagem
