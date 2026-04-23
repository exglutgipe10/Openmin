# MEGA-BRAIN PLANNER SKILL

**Framework:** Método CLOUD (extraído do vídeo "Como Construir Sozinho um Negócio de R$1 Milhão com IA")
**Versão:** 1.0
**Autor:** Baseado no framework do vídeo jZQ88RszUkE
**Mantido por:** Spartano AI

---

## OVERVIEW

Esta skill implementa o **Método CLOUD** — um framework de planejamento estratégico para construir negócios de 0 a 7 dígitos de faturamento, operados por uma única pessoa com agentes de IA.

---

## O MÉTODO CLOUD (6 ETAPAS)

```
C → Clareza      (Encontrar a dor que sangra dinheiro)
L → Leads        (Gerar demanda antes de ter produto)
A → Abordagem    (Estruturar oferta de uma página)
U → Uso Manual   (Executar manualmente antes de automatizar)
D → Deploy       (Construir MVP sozinho em horas)
E → Escala       (Crescer com agentes IA, não com funcionários)
```

---

## CONFIGURAÇÃO DO FRAMEWORK

### Nichos Prioritários (Dores Validadas)
- Saúde (clínicas médicas, odontológicas)
- Imobiliário (corretores, administradoras)
- Advocacia (escritórios)
- Infoprodutores (criadores de conteúdo)
- B2B Industrial

### Regra 10-80-10
```
Você fornece:    10% direção/contexto
IA executa:      80% do trabalho
Você refina:     10% final
```

---

## COMANDOS SIMPLIFICADOS

### BASICO (3 comandos)

| Comando | O que faz |
|---------|----------|
| `@mega-brain {nicho}` | Analisa nicho e gera plano CLOUD completo |
| `@mega-brain oferta {dor}` | Cria oferta de uma página (5 blocos) |
| `@mega-brain validar {texto}` | Valida se a oferta funciona |

### ADICIONAIS

| Comando | O que faz |
|---------|----------|
| `@mega-brain dor {nicho}` | Descobre dores com maior ticket |
| `@mega-brain leads {nicho}` | Como gerar demanda ANTES do produto |
| `@mega-brain status {faturamento}` | Onde você tá na escala (0→100k→1M) |

### REGRA

```
Escreva o que precisa, sem complicar:
- "Quero analisar nichos de saúde" → @mega-brain saúde
- "Preciso criar uma oferta pra clínica" → @mega-brain oferta clínica
- "Tenho uma oferta, valida" → @mega-brain validar [cola texto]
```

---

### *cloud-claridade {nicho}
**Executa o passo C — Descoberta de dor**

```
Passos:
1. Executar prompt de descoberta no Claude:
   "Antes de responder, me faz 10 perguntas sobre meu contexto.
    Depois, me traz 5 dores de maior ticket neste nicho."

2. Validar na vida real:
   - Ligar para 10 pessoas do nicho
   - NÃO vender — pedir conselhos
   - Documentar as dores reveladas

3. Critérios da dor ideal:
   - Custa caro se não resolver (ex: R$60k de comissão perdida)
   - Cliente paga facilmente R$2k/mês para resolver
   - É tangível e mensurável
```

### *cloud-leads {nicho}
**Executa o passo L — Geração de demanda**

```
Passos:
1. Escolher UM canal (LinkedIn para B2B, Instagram para B2C)
2. Usar IA para criar conteúdo em escala:
   - Ideias de posts focados na dor
   - Roteiros para vídeos/carrosséis
   - Chamadas para ação (CTA)
3. Criar lista de espera ANTES do produto pronto
4. Usar tráfego pago para escalar conteúdo que já funcionou orgânico

Canais recomendados:
- LinkedIn: melhor para B2B e nichos profissionais
- Instagram: B2C e produtos acessíveis
- YouTube: conteúdo longo e educação
```

### *cloud-oferta {problema}
**Executa o passo A — Estruturar oferta de uma página**

```
Template de Oferta (5 blocos):

┌─────────────────────────────────────┐
│ 1. PROBLEMA                         │
│    "O que está acontecendo"          │
│                                     │
│ 2. PROMESSA                         │
│    "O que vai mudar"                │
│                                     │
│ 3. PRAZO                            │
│    "Em quanto tempo"                │
│                                     │
│ 4. PREÇO                            │
│    "Quanto custa"                   │
│                                     │
│ 5. GARANTIA                         │
│    "Reversão de risco"             │
└─────────────────────────────────────┘

Exemplo bom vs ruim:
RUIM: "Implemento IA na sua clínica por R$5.000"
BOM:  "Nunca mais perder um paciente no WhatsApp.
       Agendamento melhor em 30 dias por R$2.000/mês
       ou devolvo seu dinheiro."

Regra: Tirar risco = destranca venda
```

### *cloud-manual {processo}
**Executa o passo U — Uso manual antes de automatizar**

```
Template de Mapeamento (3 colunas):

┌──────────────┬──────────────┬──────────────┐
│ ENTRADAS     │ PASSOS       │ SAÍDAS       │
│ (inputs)     │ (execução)   │ (resultados)│
├──────────────┼──────────────┼──────────────┤
│ Lead entra   │ 1. Responde  │ Agendamento  │
│ pelo WhatsApp │ 2. Qualifica │ confirmado   │
│              │ 3. Agenda    │              │
└──────────────┴──────────────┴──────────────┘

3 tarefas:
1. Mapear fluxo na planilha
2. Executar manualmente para 3-5 clientes pagantes
3. Documentar: tempo gasto, obstáculos, passos

REGRA CRÍTICA: Se não entendeu o processo na mão,
a IA vai automatizar o fracasso.
```

### *cloud-deploy {funcionalidade}
**Executa o passo D — Construir MVP**

```
Stack recomendada:
- Prototipagem: Claude Code, Lovable
- Automação: n8n, API WhatsApp
- Construção: Chat (pensar), Work/Callwork (agendar), Code (construir)

3 tarefas:
1. Fazer protótipo clicável PRIMEIRO
   - Não é produto final
   - Testar com 5 clientes
   - Observar onde clicam, o que perguntam

2. Construir MVP mínimo
   - Apenas funcionalidade essencial
   - Zero feature extra
   - Complexidade mata, simplicidade vende

3. Integrar com existente
   - n8n para automação
   - WhatsApp API para conversa
   - Plataforma de cobrança

Custo real: ~R$50/mês vs R$12.000/ano ferramenta anterior
```

### *cloud-escala {faturamento}
**Executa o passo E — Escala com agentes IA**

```
3 fases de escala:

FASE 1: 0 → R$100k/mês
- FazER TUDO, mas com IA ayudando em tudo
- Regra 10-80-10 aplicada em todas tarefas
- Você vira 10x mais produtivo

FASE 2: R$100k → R$1M/mês
- Parar de executar, começar a construir sistemas
- Tarefas agendadas no Callwork
- Integrações entre ferramentas
- Agentes de WhatsApp atendendo
- Você vira ARQUITETO, não pedreiro

FASE 3: Acima de R$1M/mês
- Empilhar agentes em fluxos fechados
- Automatizar TUDO que pode ser automático
- Focar 100% em: estratégia, novas ofertas, contratações pontuais
- Você é o DIRETOR do filme

Exemplo automação:
"Pegar dados financeiros toda segunda-feira 8h,
gerar análise completa e entregar"
→ Configura uma vez, roda para sempre
```

---

## TEMPLATES DE PROMPTS

### Prompt Descoberta (para novo nicho)
```
"Claude, antes de responder, me faz 10 perguntas sobre
meu contexto. Depois, me traz 5 dores de maior ticket
neste nicho [NOME DO NICHO]."
```

### Validação de Dor (ligações reais)
```
"Olá, não estou vendendo nada. Estou buscando
conselhos sobre [nich]. O que mais te frustra no dia a dia?"
```

### Briefing para Agente IA
```
PAPEL: Você é um agente de [FUNÇÃO] especializado em [NICH].

CONTEXTO DO NEGÓCIO:
- Problema principal: [DOR]
- Oferta: [OFERTA]
- Fluxo de trabalho: [MAPEADO]

ENTRADA: [O que recebe]
PASSOS: [O que faz]
SAÍDA: [O que entrega]

REGRA: Se não souber, PERGUNTE. Não invente.
```

---

## VALIDAÇÕES E CHECKLISTS

### Checklist Clareza (Passo C)
- [ ] Nicho escolhido (saúde, imob, advocacia, infoprodutos)
- [ ] 10 perguntas feitas ao Claude
- [ ] 5 dores identificadas
- [ ] Validação com 10 ligações reais
- [ ] Dor tem ticket mínimo R$2k/mês

### Checklist Leads (Passo L)
- [ ] Canal único selecionado
- [ ] Conteúdo sendo produzido com IA
- [ ] CTA claro (link na bio, lista espera)
- [ ] Lista de interessados criada ANTES do produto
- [ ] Tráfego pago testado no conteúdo que funcionou

### Checklist Oferta (Passo A)
- [ ] 5 blocos preenchidos (Problema/Promessa/Prazo/Preço/Garantia)
- [ ] Garantia destrava o risco
- [ ] Apresentação = Transformação (não tecnologia)
- [ ] Testado com as 10 pessoas da validação

### Checklist Uso Manual (Passo U)
- [ ] Fluxo mapeado em 3 colunas
- [ ] 3-5 clientes executados manualmente
- [ ] Documentação completa do processo
- [ ] Tempo gasto: _____ minutos/cliente
- [ ] Briefing do agente criado

### Checklist Deploy (Passo D)
- [ ] Protótipo clicável feito
- [ ] Testado com 5 clientes reais
- [ ] Funcionalidade essencial only
- [ ] Integração com WhatsApp/n8n
- [ ] MVP no ar e clients paying

### Checklist Escala (Passo E)
- [ ] Regra 10-80-10 em todas tarefas
- [ ] Tarefas recorrentes agendadas no Callwork
- [ ] Agentes autônomos operando
- [ ] Análise financeira automática
- [ ] Fase atual: ____ (0-100k / 100k-1M / 1M+)

---

## FERRAMENTAS DO ECOSSISTEMA

| Função | Ferramenta |
|--------|-------------|
| Pensar/Planejar | Claude Chat |
| Tarefas Recorrentes | Claude Work/Callwork |
| Construir/Programar | Claude Code |
| Prototipar | Lovable |
| Conteúdo Áudio | ElevenLabs, HeyGen |
| Automação | n8n |
| Comunicação | WhatsApp API |

---

##ANTI-PATTERNS

1. **C → Pular validação**: Construir antes de validar dor
2. **L → Construir produto primeiro**: Demanda ANTES de produto
3. **A → Oferecer tecnologia**: Cliente compra transformação, não IA
4. **U → Pular execução manual**: Automatizar sem entender processo
5. **D → Feature bloat**: MVP complexo ao invés de mínimo
6. **E → Contratar pessoas**: Escala com agentes IA, não funcionários

---

## FONTES

- Vídeo: https://www.youtube.com/watch?v=jZQ88RszUkE
- Método: CLOUD Framework
- Baseado em: Construção de negócio solo com IA (Agentor, 3 negócios, 6 dígitos/mês)